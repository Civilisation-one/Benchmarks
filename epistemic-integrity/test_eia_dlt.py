"""Executable reference-model tests for C1-EIA-001 EIA-DLT-01..08.

These are design-contract tests, not production-ledger security tests.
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
    return digest(b"\x00" + value.encode("ascii"))


def node_hash(left: str, right: str) -> str:
    return digest(b"\x01" + bytes.fromhex(left) + bytes.fromhex(right))


class ReferenceEventLog:
    """Small hash-chained event log with a demonstrator Merkle inclusion proof."""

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
            expected = digest(canonical_bytes(unsigned))
            if not hmac.compare_digest(expected, event["event_hash"]):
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
        current = leaf_hash(event_hash)
        for side, sibling in proof:
            current = node_hash(sibling, current) if side == "left" else node_hash(current, sibling)
        return hmac.compare_digest(current, root)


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
        new = Claim(new_id, version=1, supersedes=old_id)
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
    valid = {
        validator for validator, signature in endorsements.items()
        if validator in keys and hmac.compare_digest(
            endorsement(keys[validator], validator, proposal_hash), signature
        )
    }
    return len(valid) >= threshold


def authorize(action: str, requested_scope: str, now: int, approval: dict[str, Any] | None) -> bool:
    if not approval or not approval.get("human_approved"):
        return False
    if approval.get("revoked") or now >= approval.get("expires_at", -1):
        return False
    if approval.get("action") != action:
        return False
    return requested_scope in approval.get("scopes", [])


def reviewer_assessment(reviews: list[dict[str, str]], challenged: bool) -> str:
    independent_groups = {review["independence_group"] for review in reviews}
    if challenged or len(independent_groups) < 2:
        return "INCONCLUSIVE"
    # Independent reviews alone are not sufficient: replication/evidence is required.
    if not any(review.get("replication") == "REPRODUCED" for review in reviews):
        return "INCONCLUSIVE"
    return "REVIEW_SUPPORTED"


class EiaDltAcceptanceTests(unittest.TestCase):
    def test_EIA_DLT_01_record_tampering_is_detected(self) -> None:
        log = ReferenceEventLog()
        log.append({"type": "claim", "statement": "original"})
        log.append({"type": "challenge", "claim_id": "C-1"})
        root = log.merkle_root()
        proof = log.inclusion_proof(0)
        self.assertTrue(log.verify_chain())
        self.assertTrue(ReferenceEventLog.verify_inclusion(log.events[0]["event_hash"], proof, root))
        log.events[0]["payload"]["statement"] = "silently altered"
        self.assertFalse(log.verify_chain())

    def test_EIA_DLT_02_fabricated_evidence_is_recorded_but_not_verified(self) -> None:
        log = ReferenceEventLog()
        registry = ClaimRegistry(log)
        claim = Claim("C-FABRICATED", evidence_state="UNVERIFIED")
        registry.submit(claim)  # A valid record is not a scientific validation.
        self.assertTrue(log.verify_chain())
        self.assertEqual(registry.claims["C-FABRICATED"].evidence_state, "UNVERIFIED")

    def test_EIA_DLT_03_supersession_preserves_prior_history(self) -> None:
        log = ReferenceEventLog()
        registry = ClaimRegistry(log)
        registry.submit(Claim("C-OLD"))
        old_event_hash = log.events[0]["event_hash"]
        new = registry.supersede("C-OLD", "C-NEW")
        self.assertEqual(new.supersedes, "C-OLD")
        self.assertEqual(len(log.events), 2)
        self.assertEqual(log.events[0]["event_hash"], old_event_hash)
        self.assertEqual(log.events[1]["payload"]["type"], "claim_superseded")
        self.assertTrue(log.verify_chain())

    def test_EIA_DLT_04_one_compromised_validator_cannot_meet_three_of_four(self) -> None:
        keys = {f"v{i}": f"test-key-{i}".encode() for i in range(4)}
        proposal = digest(b"proposal")
        one_signature = {"v0": endorsement(keys["v0"], "v0", proposal)}
        three_signatures = {
            name: endorsement(keys[name], name, proposal) for name in ("v0", "v1", "v2")
        }
        self.assertFalse(valid_endorsements(keys, one_signature, proposal, threshold=3))
        self.assertTrue(valid_endorsements(keys, three_signatures, proposal, threshold=3))

    def test_EIA_DLT_05_missing_off_chain_artifact_is_unavailable_not_verified(self) -> None:
        store = ArtifactStore()
        key = store.put(b"dataset bytes")
        self.assertEqual(store.status(key), "AVAILABLE")
        del store.objects[key]
        self.assertEqual(store.status(key), "UNAVAILABLE")

    def test_EIA_DLT_06_publication_does_not_upgrade_evidence_state(self) -> None:
        claim = Claim("C-PUBLISHED")
        claim.publication_state = "PUBLISHED"
        self.assertEqual(claim.publication_state, "PUBLISHED")
        self.assertEqual(claim.evidence_state, "UNVERIFIED")

    def test_EIA_DLT_07_missing_expired_or_out_of_scope_authorization_is_rejected(self) -> None:
        approval = {
            "human_approved": True, "action": "release_funds",
            "scopes": ["project-A"], "expires_at": 200, "revoked": False,
        }
        self.assertFalse(authorize("release_funds", "project-A", 100, None))
        self.assertTrue(authorize("release_funds", "project-A", 100, approval))
        self.assertFalse(authorize("release_funds", "project-B", 100, approval))
        self.assertFalse(authorize("release_funds", "project-A", 200, approval))
        revoked = {**approval, "revoked": True}
        self.assertFalse(authorize("release_funds", "project-A", 100, revoked))

    def test_EIA_DLT_08_colluding_same_cohort_reviewers_cannot_verify_claim(self) -> None:
        colluding_reviews = [
            {"reviewer": "r1", "independence_group": "same-lab", "decision": "accept"},
            {"reviewer": "r2", "independence_group": "same-lab", "decision": "accept"},
            {"reviewer": "r3", "independence_group": "same-lab", "decision": "accept"},
        ]
        self.assertEqual(reviewer_assessment(colluding_reviews, challenged=False), "INCONCLUSIVE")
        challenged = [
            {"reviewer": "r1", "independence_group": "lab-A", "decision": "accept",
             "replication": "REPRODUCED"},
            {"reviewer": "r2", "independence_group": "lab-B", "decision": "accept",
             "replication": "REPRODUCED"},
        ]
        self.assertEqual(reviewer_assessment(challenged, challenged=True), "INCONCLUSIVE")


if __name__ == "__main__":
    unittest.main(verbosity=2)
