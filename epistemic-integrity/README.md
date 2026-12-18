# C1-EIA-001 — EIA-DLT acceptance protocol

**Status:** Proposed acceptance protocol; executable reference-model tests are supplied, but no production ledger integration is claimed.  
**Suite:** EIA-DLT-01 through EIA-DLT-08  
**Version:** 0.2

## Purpose and boundary

This suite tests the separation between record integrity, provenance, scientific verification, publication, and authorization. The Python tests use an in-memory reference model and Python's standard library. They are design-contract tests, **not** a security certification or integration test of a production ledger, identity provider, artifact store, reviewer network, or authorization service.

A passing unit test establishes only that the reference model enforces the specific asserted rule. It does not establish that production components do so.

## Invariants

- **EIA-02 Provenance:** origin and method references are bound to versioned claim events.
- **EIA-05 Reversibility without silent erasure:** corrections and challenges append new events; prior events remain addressable, subject to privacy-safe off-chain retention and redaction controls.
- **EIA-07 Integrity is not truth:** cryptographic integrity never upgrades scientific evidence state.
- Publication state and evidence state are independent.
- Ledger validity never grants authority to execute a consequential action.
- Validator and reviewer independence are assumptions to test, not labels to trust.

## Test catalogue

| ID | Adversarial scenario | Required assertion |
|---|---|---|
| EIA-DLT-01 | Tampered leaf, sibling proof, root and event; rewritten history | Altered proof/content fails against a retained root. A self-consistent rewrite demonstrates why independently witnessed checkpoints are required. |
| EIA-DLT-02 | Fabricated evidence with a valid record hash | Submission can be recorded, but evidence remains UNVERIFIED. |
| EIA-DLT-03 | Supersede an incorrect claim | New version links to the old version; prior event remains in history. |
| EIA-DLT-04 | Invalid, unknown and insufficient validator endorsements | Invalid/unknown endorsements do not count; invalid threshold configuration is rejected. Threshold compromise remains a stated limitation. |
| EIA-DLT-05 | Missing or modified off-chain artifact | Missing is UNAVAILABLE; changed bytes are INVALID. |
| EIA-DLT-06 | Publish before scientific review | Publication can be PUBLISHED while evidence remains UNVERIFIED. |
| EIA-DLT-07 | Unauthorized, wrong-scope, expired, forged or replayed action | Fixture authorization rejects these cases using action/resource/policy/expiry/nonce binding. |
| EIA-DLT-08 | Correlated, duplicate or poorly evidenced reviewers | Such cases remain INCONCLUSIVE; REVIEW_SUPPORTED is not VERIFIED. |

## Run

From the repository root:

```bash
python -m unittest discover -s epistemic-integrity -p 'test_*.py' -v
```

Python 3.10+; no third-party packages required.

## Outcome semantics

- **UNIT_TEST_PASS:** the specific reference-model assertion passed.
- **UNIT_TEST_FAIL:** the assertion failed.
- **PROTOCOL_ACCEPTANCE:** a separate review decision after required evidence and protocol criteria are assessed; not implied by unit tests.
- **PRODUCTION_ASSURANCE:** requires integration tests against deployed components, operational evidence, and independent review.
- **INCONCLUSIVE:** required evidence, environment, independent assessment, or production integration is missing.

A green GitHub Actions job reports unit-test execution only. It must not be interpreted as protocol acceptance, production verification, or security certification.

## Required production follow-up

1. **Transparency checkpoints:** implement signed tree heads/checkpoints, independent witnesses or monitors, consistency proofs, split-view detection, checkpoint retention and recovery. Inclusion proofs alone do not establish global log consistency. A hash chain can be rewritten if an attacker can replace the entire history and no trusted checkpoint exists.
2. **Cryptography and identity:** replace fixture HMACs with the production signature scheme; test canonical serialization, key rotation/revocation, algorithm agility, identity binding and signature verification.
3. **Consensus:** test the actual consensus protocol, validator admission/removal, equivocation, finality, forks, recovery, and threshold compromise. The current test checks endorsement counting only; it is not a BFT consensus simulation.
4. **Artifacts:** test real retrieval, replication, retention, access control, privacy deletion/redaction, corruption detection and recovery.
5. **Authorization:** test the real policy/identity service, signed decisions, approver identity, exact action/resource, policy version, expiry, revocation, unique request IDs/nonces, replay prevention, separation of duties and fail-closed execution.
6. **Reviewer independence:** validate affiliation and conflict data using independently sourced evidence; assess shared funding, governance, employment, supervision and control. A reviewer count or caller-supplied cohort label is not an independence metric.
7. **Error rates:** publish false-acceptance and false-rejection measurements with denominators, sampling design, uncertainty and known blind spots.

## Known limitations

- The event chain, Merkle tree and HMACs are pedagogical fixtures, not audited cryptography.
- The rewritten-history case demonstrates the need for externally retained checkpoints; checkpoint signing and witness protocols are not implemented here.
- The validator test models endorsement counting, not a Byzantine fault-tolerant consensus protocol.
- Artifact availability is simulated in memory; replication and recovery are not implemented.
- Authorization HMAC is a symmetric test double. It does not establish human identity, trusted approval, or production policy enforcement.
- Reviewer affiliation and conflict fields are caller-supplied fixture data. The model cannot establish real-world independence or detect all collusion.
- REVIEW_SUPPORTED is a limited fixture outcome, never VERIFIED.
- These tests cannot prove truth, scientific validity, or absence of all attacks.

## Acceptance rule

Do not mark production EIA-DLT complete until reference tests pass, production integration tests exist for deployed components, limitations are documented, and an independent reviewer has examined the evidence. Missing production components or unauthenticated assumptions are INCONCLUSIVE, not PASS.
