"""Adversarial reference-model tests for C1-EIA-001 EIA-DLT-01..08.

These tests exercise a pedagogical model only. They are not production cryptography,
consensus, identity, authorization, reviewer-independence, or storage assurance.
Run: python -m unittest discover -s epistemic-integrity -p 'test_*.py' -v
"""
from __future__ import annotations

import hashlib
import hmac
import json
import unittest
from dataclasses import dataclass
from typing import Any


def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def leaf_hash(value: str) -> str:
    return digest(b"\\x00" + value.encode("ascii"))


def node_hash(left: str, right: str) -> str:
    return digest(b"\\x01" + bytes.fromhex(left) + bytes.fromhex(right))


class ReferenceEventLog:
    """Small hash-chained log and demonstrator Merkle inclusion proof."""

    def __init__(self) -> None:
        self.events: list[dict[str, Any]] = []

    def append(self, payload: dict[str, Any]) -> dict[str, Any]:
        previous = self.events[-1]["event_hash"] if self.events else None
        event = {"sequence": len(self.events), "previous_hash": previous, "payload": payload}
        event["event_hash"] = digest(canonical_bytes(event))
        self.events.append(event)
        return event

    def verify_chain(self) -> bool:
        previous = None
        for index, event in enumerate(self.events):
            if event["sequence"] != index or event["previous_hash"] != previous:
                return False
            unsigned = {k: v for k, v in event.items() if k != "event_hash"}
            if not hmac.compare_digest(digest(canonical_bytes(unsigned)), event["event_hash"]):
                return False
            previous = event["event_hash"]
        return True

    def merkle_root(self) -> str | None:
        if not self.events:
            return None
        level = [leaf_hash(event["event_hash"]) for event in self.events]
        while len(level) > 1:
            if len(level) % 2:
                level.append(level[-1])
            level = [node_hash(level[i], level[i + 1]) for i in range(0, len(level), 2)]
        return level[0]

    def inclusion_proof(self, index: int) -> list[tuple[str, str]]:
        if not 0 <= index < len(self.events):
            raise IndexError(index)
        level = [leaf_hash(event["event_hash"]) for event in self.events]
        cursor = index
        proof: list[tuple[str, str]] = []
        while len(level) > 1:
            if len(level) % 2:
                level.append(level[-1])
            sibling = cursor - 1 if cursor % 2 else cursor + 1
            proof.append(("left" if cursor % 2 else "right", level[sibling]))
            level = [node_hash(level[i], level[i + 1]) for i in range(0, len(level), 2)]
            cursor //= 2
        return proof

    @staticmethod
    def verify_inclusion(event_hash: str, proof: list[tuple[str, str]], root: str) -> bool:
        try:
            current = leaf_hash(event_hash)
            for side, sibling in proof:
                if side not in ("left", "right"):
                    return False
                current = node_hash(sibling, current) if side == "left" else node_hash(current, sibling)
            return hmac.compare_digest(current, root)
        except (ValueError, TypeError):
            return False


@dataclass
class Claim:
    claim_id: str
    version: int = 1
    evidence_state: str = "UNVERIFIED"
    publication_state: str = "UNPUBLISHED"
    supersedes: str | None = None


class ClaimRegistry:
    def __init__(self, log: ReferenceEventLog) -> None:
        self.log = log
        self.claims: dict[str, Claim] = {}

    def submit(self, claim: Claim) -> None:
        self.claims[claim.claim_id] = claim
        self.log.append({"type": "claim_submitted", "claim_id": claim.claim_id,
                         "version": claim.version, "evidence_state": claim.evidence_state})

    def supersede(self, old_id: str, new_id: str) -> Claim:
        old = self.claims[old_id]
        new = Claim(new_id, version=old.version + 1, supersedes=old_id)
        self.claims[new_id] = new
        self.log.append({"type": "claim_superseded", "old_id": old_id, "new_id": new_id})
        return new


class ArtifactStore:
    def __init__(self) -> None:
        self.objects: dict[str, bytes] = {}

    def put(self, data: bytes) -> str:
        key = digest(data)
        self.objects[key] = data
        return key

    def status(self, key: str) -> str:
        if key not in self.objects:
            return "UNAVAILABLE"
        return "AVAILABLE" if digest(self.objects[key]) == key else "INVALID"


def endorsement(secret: bytes, validator: str, proposal_hash: str) -> str:
    return hmac.new(secret, f"{validator}:{proposal_hash}".encode(), hashlib.sha256).hexdigest()


def valid_endorsements(
    keys: dict[str, bytes], endorsements: dict[str, str], proposal_hash: str, threshold: int
) -> bool:
    if not 1 <= threshold <= len(keys):
        raise ValueError("threshold must be between 1 and validator count")
    valid = {
        validator for validator, signature in endorsements.items()
        if validator in keys and hmac.compare_digest(
            endorsement(keys[validator], validator, proposal_hash), signature
        )
    }
    return len(valid) >= threshold


def authorization_payload(approval: dict[str, Any]) -> bytes:
    fields = {k: approval[k] for k in (
        "approver", "action", "resource", "policy_version", "expires_at", "nonce"
    )}
    return json.dumps(fields, sort_keys=True, separators=(",", ":")).encode()


class AuthorizationFixture:
    """HMAC test double for signed, scoped, one-use authorization; not production IAM."""

    def __init__(self, issuer_key: bytes) -> None:
        self.issuer_key = issuer_key
        self.used_nonces: set[str] = set()

    def sign(self, approval: dict[str, Any]) -> str:
        return hmac.new(self.issuer_key, authorization_payload(approval), hashlib.sha256).hexdigest()

    def authorize(
        self, action: str, resource: str, now: int, approval: dict[str, Any] | None,
        signature: str | None, expected_policy_version: str
    ) -> bool:
        if not approval or not signature:
            return False
        try:
            expected = self.sign(approval)
            required = {"approver", "action", "resource", "policy_version", "expires_at", "nonce"}
            if not required.issubset(approval):
                return False
            if not hmac.compare_digest(expected, signature):
                return False
            if not approval["approver"] or approval["action"] != action or approval["resource"] != resource:
                return False
            if approval["policy_version"] != expected_policy_version or now >= approval["expires_at"]:
                return False
            nonce = approval["nonce"]
            if not nonce or nonce in self.used_nonces:
                return False
            self.used_nonces.add(nonce)
            return True
        except (KeyError, TypeError, ValueError):
            return False


def reviewer_assessment(reviews: list[dict[str, str]], challenged: bool) -> str:
    """Return REVIEW_SUPPORTED only as a limited fixture result, never VERIFIED."""
    reviewer_ids = [r.get("reviewer", "") for r in reviews]
    if challenged or not reviews or not all(reviewer_ids) or len(set(reviewer_ids)) != len(reviewer_ids):
        return "INCONCLUSIVE"
    required = ("independence_group", "affiliation_evidence", "conflict_assessment", "replication")
    if any(not all(review.get(k) for k in required) for review in reviews):
        return "INCONCLUSIVE"
    if any(review["conflict_assessment"] != "NO_KNOWN_CONFLICT" for review in reviews):
        return "INCONCLUSIVE"
    groups = {review["independence_group"] for review in reviews}
    if len(groups) < 2 or not all(r["replication"] == "REPRODUCED" for r in reviews):
        return "INCONCLUSIVE"
    # Supplied affiliation/conflict fields are fixture assertions, not independently authenticated facts.
    return "REVIEW_SUPPORTED"


class EiaDltAdversarialTests(unittest.TestCase):
    def test_EIA_DLT_01_tampering_and_unanchored_rewrite_limits(self) -> None:
        log = ReferenceEventLog()
        for i in range(5):
            log.append({"type": "claim", "statement": f"claim-{i}"})
        trusted_root = log.merkle_root()
        proof = log.inclusion_proof(2)
        event_hash = log.events[2]["event_hash"]
        self.assertTrue(ReferenceEventLog.verify_inclusion(event_hash, proof, trusted_root))
        bad_proof = list(proof)
        side, sibling = bad_proof[0]
        bad_proof[0] = (side, "00" * 32)
        self.assertFalse(ReferenceEventLog.verify_inclusion(event_hash, bad_proof, trusted_root))
        self.assertFalse(ReferenceEventLog.verify_inclusion(digest(b"wrong leaf"), proof, trusted_root))
        self.assertFalse(ReferenceEventLog.verify_inclusion(event_hash, proof, digest(b"wrong root")))
        log.events[2]["payload"]["statement"] = "tampered"
        self.assertFalse(log.verify_chain())
        # A complete rewrite can be internally consistent; only comparison to an independently
        # retained checkpoint detects that rewrite. This model does not implement checkpoint signing.
        rewritten = ReferenceEventLog()
        rewritten.append({"type": "claim", "statement": "attacker's replacement history"})
        self.assertTrue(rewritten.verify_chain())
        self.assertNotEqual(rewritten.merkle_root(), trusted_root)

    def test_EIA_DLT_02_fabricated_evidence_remains_unverified(self) -> None:
        log = ReferenceEventLog()
        registry = ClaimRegistry(log)
        registry.submit(Claim("C-FABRICATED", evidence_state="UNVERIFIED"))
        self.assertTrue(log.verify_chain())
        self.assertEqual(registry.claims["C-FABRICATED"].evidence_state, "UNVERIFIED")

    def test_EIA_DLT_03_supersession_preserves_prior_history(self) -> None:
        log = ReferenceEventLog()
        registry = ClaimRegistry(log)
        registry.submit(Claim("C-OLD", version=4))
        old_event_hash = log.events[0]["event_hash"]
        new = registry.supersede("C-OLD", "C-NEW")
        self.assertEqual(new.version, 5)
        self.assertEqual(new.supersedes, "C-OLD")
        self.assertEqual(len(log.events), 2)
        self.assertEqual(log.events[0]["event_hash"], old_event_hash)
        self.assertTrue(log.verify_chain())

    def test_EIA_DLT_04_validator_signatures_and_threshold_boundaries(self) -> None:
        keys = {f"v{i}": f"test-key-{i}".encode() for i in range(4)}
        proposal = digest(b"proposal")
        one = {"v0": endorsement(keys["v0"], "v0", proposal)}
        three = {name: endorsement(keys[name], name, proposal) for name in ("v0", "v1", "v2")}
        self.assertFalse(valid_endorsements(keys, one, proposal, 3))
        self.assertTrue(valid_endorsements(keys, three, proposal, 3))
        self.assertFalse(valid_endorsements(keys, {"intruder": "fake"}, proposal, 3))
        self.assertFalse(valid_endorsements(keys, {"v0": "bad-signature", **{
            n: endorsement(keys[n], n, proposal) for n in ("v1", "v2")
        }}, proposal, 3))
        with self.assertRaises(ValueError):
            valid_endorsements(keys, three, proposal, 0)
        with self.assertRaises(ValueError):
            valid_endorsements(keys, three, proposal, 5)
        # Three compromised validator keys satisfy a 3-of-4 threshold: this is a limitation,
        # not a proof of BFT safety or resistance to threshold compromise.
        self.assertTrue(valid_endorsements(keys, three, proposal, 3))

    def test_EIA_DLT_05_missing_and_corrupted_artifacts(self) -> None:
        store = ArtifactStore()
        key = store.put(b"dataset bytes")
        self.assertEqual(store.status(key), "AVAILABLE")
        store.objects[key] = b"modified bytes"
        self.assertEqual(store.status(key), "INVALID")
        del store.objects[key]
        self.assertEqual(store.status(key), "UNAVAILABLE")

    def test_EIA_DLT_06_publication_does_not_upgrade_evidence(self) -> None:
        claim = Claim("C-PUBLISHED")
        claim.publication_state = "PUBLISHED"
        self.assertEqual(claim.publication_state, "PUBLISHED")
        self.assertEqual(claim.evidence_state, "UNVERIFIED")

    def test_EIA_DLT_07_authorization_binding_and_replay(self) -> None:
        fixture = AuthorizationFixture(b"test-issuer-key")
        approval = {
            "approver": "human-42", "action": "release_funds", "resource": "project-A",
            "policy_version": "policy-7", "expires_at": 200, "nonce": "request-unique-1",
        }
        signature = fixture.sign(approval)
        self.assertTrue(fixture.authorize("release_funds", "project-A", 100, approval, signature, "policy-7"))
        self.assertFalse(fixture.authorize("release_funds", "project-A", 100, approval, signature, "policy-7"))
        fresh = {**approval, "nonce": "request-unique-2"}
        fresh_sig = fixture.sign(fresh)
        self.assertFalse(fixture.authorize("release_funds", "project-B", 100, fresh, fresh_sig, "policy-7"))
        self.assertFalse(fixture.authorize("other_action", "project-A", 100, fresh, fresh_sig, "policy-7"))
        self.assertFalse(fixture.authorize("release_funds", "project-A", 100, fresh, "forged", "policy-7"))
        self.assertFalse(fixture.authorize("release_funds", "project-A", 100, fresh, fresh_sig, "old-policy"))
        expired = {**approval, "nonce": "request-expired", "expires_at": 100}
        self.assertFalse(fixture.authorize("release_funds", "project-A", 100, expired, fixture.sign(expired), "policy-7"))
        self.assertFalse(fixture.authorize("release_funds", "project-A", 100, None, None, "policy-7"))

    def test_EIA_DLT_08_reviewer_fixtures_do_not_establish_independence(self) -> None:
        same_cohort = [
            {"reviewer": f"r{i}", "independence_group": "same-lab",
             "affiliation_evidence": "fixture-only", "conflict_assessment": "NO_KNOWN_CONFLICT",
             "replication": "REPRODUCED"} for i in range(3)
        ]
        self.assertEqual(reviewer_assessment(same_cohort, False), "INCONCLUSIVE")
        duplicate_ids = [dict(same_cohort[0]), dict(same_cohort[0])]
        self.assertEqual(reviewer_assessment(duplicate_ids, False), "INCONCLUSIVE")
        missing_affiliation = [dict(same_cohort[0]), {**same_cohort[1], "independence_group": "lab-B",
                              "affiliation_evidence": ""}]
        self.assertEqual(reviewer_assessment(missing_affiliation, False), "INCONCLUSIVE")
        shared_control = [{**same_cohort[0], "independence_group": "lab-A",
                           "conflict_assessment": "SHARED_CONTROL"},
                          {**same_cohort[1], "independence_group": "lab-B"}]
        self.assertEqual(reviewer_assessment(shared_control, False), "INCONCLUSIVE")
        independent_fixture = [{**same_cohort[0], "independence_group": "lab-A"},
                               {**same_cohort[1], "independence_group": "lab-B"}]
        self.assertEqual(reviewer_assessment(independent_fixture, False), "REVIEW_SUPPORTED")
        self.assertEqual(reviewer_assessment(independent_fixture, True), "INCONCLUSIVE")
        # REVIEW_SUPPORTED is deliberately not VERIFIED; fixture labels are not authenticated facts.


if __name__ == "__main__":
    unittest.main(verbosity=2)
