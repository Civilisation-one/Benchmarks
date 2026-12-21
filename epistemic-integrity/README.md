# C1-EIA-001 — EIA-DLT acceptance protocol

**Status:** Proposed acceptance protocol; executable reference-model tests are supplied, but no production ledger integration is claimed.  
**Suite:** EIA-DLT-01 through EIA-DLT-08  
**Version:** 0.1

## Purpose and boundary

This suite tests the required separation between record integrity, provenance, scientific verification, publication, and authorization. The Python tests use a deliberately small in-memory reference model and Python's standard library. They are executable design-contract tests, **not** a security certification or an integration test of Ethereum, Hyperledger Fabric, IPFS, a production Merkle transparency log, a real identity provider, or a real authorization service.

A passing reference-model test means only that the reference model enforces the tested rule. Production implementations must repeat the scenarios against their actual cryptographic libraries, ledger, storage, identity, reviewer, and execution components.

## Invariants

- **EIA-02 Provenance:** origin and method references are bound to versioned claim events.
- **EIA-05 Reversibility without silent erasure:** corrections and challenges append new events; prior events remain addressable, subject to privacy-safe off-chain retention and redaction controls.
- **EIA-07 Integrity is not truth:** cryptographic integrity never upgrades scientific evidence state.
- Publication state and evidence state are independent.
- Ledger validity never grants authority to execute a consequential action.
- Validator and reviewer independence are assumptions to test, not labels to trust.

## Test catalogue

| ID | Scenario | Required assertion |
|---|---|---|
| EIA-DLT-01 | Tamper with a committed record | Hash-chain and inclusion-proof validation detect altered content. |
| EIA-DLT-02 | Submit fabricated evidence with a valid record hash | Submission can be recorded, but evidence remains UNVERIFIED. |
| EIA-DLT-03 | Supersede an incorrect claim | New version links to the old version; old event remains in history. |
| EIA-DLT-04 | Compromise one validator | One validator cannot satisfy a 3-of-4 endorsement threshold. This does not establish safety against threshold compromise. |
| EIA-DLT-05 | Remove an off-chain artifact | Availability becomes UNAVAILABLE; integrity and availability remain separate. |
| EIA-DLT-06 | Publish before scientific review | Publication can be PUBLISHED while evidence remains UNVERIFIED. |
| EIA-DLT-07 | Attempt unauthorized execution | Missing, expired, or out-of-scope authorization is rejected. |
| EIA-DLT-08 | Coordinated reviewer collusion | Correlated reviews alone cannot produce VERIFIED; a challenge remains visible. |

## Run

From the repository root:

```bash
python -m unittest discover -s epistemic-integrity -p 'test_*.py' -v
```

Python 3.10+; no third-party packages required.

## Interpretation of outcomes

- **PASS:** the specific asserted behavior in the reference model passed.
- **FAIL:** the asserted behavior did not hold.
- **INCONCLUSIVE:** the test cannot establish the property because required evidence, environment, independent review, or production integration is missing.

The unit-test runner reports test pass/fail. It does not declare the production system verified. Production run records must additionally include commit, environment, configuration, fixture hashes, outputs, limitations, and independent review.

## Required production follow-up

1. Replace fixture HMACs with the production identity/signature scheme and test key rotation, revocation, algorithm agility, canonical serialization, and signature verification.
2. Test the actual ledger consensus model, validator admission/removal, equivocation handling, finality, forks, recovery, and threshold compromise.
3. Test Merkle inclusion **and consistency** proofs with independent witnesses/monitors; a single inclusion proof does not establish global log consistency.
4. Test off-chain artifact retrieval, replication, retention, access controls, privacy deletion/redaction, and hash verification.
5. Test authorization service integration, policy versioning, expiry, revocation, separation of duties, and fail-closed execution.
6. Measure reviewer independence and collusion resistance using declared affiliation/conflict data and adversarial scenarios. A reviewer count is not an independence metric.
7. Publish false-acceptance and false-rejection measurements with denominators, sampling design, uncertainty, and known blind spots.

## Known limitations

- The in-memory event chain and Merkle proof are pedagogical reference implementations, not audited cryptography.
- HMAC fixtures are symmetric test doubles, not public-key signatures or non-repudiation.
- The validator test models a threshold rule; it does not simulate a full Byzantine fault-tolerant consensus protocol.
- Artifact availability is simulated in memory.
- Reviewer cohort identifiers are test fixtures; real-world collusion detection is not solved by this test.
- The authorization model is a deterministic policy fixture, not a production identity or policy engine.
- These tests cannot prove truth, scientific validity, or absence of all attacks.

## Non-production porting caveats

The reference model in `test_eia_dlt.py` takes three shortcuts that are acceptable for design-contract tests but **must not be copied into a production implementation**:

1. **Odd-leaf Merkle duplication without a tree-size commitment.** `merkle_root()` (lines 62-63) and `inclusion_proof()` (lines 74-75) duplicate the last node when a level has an odd count, and the root is not bound to the number of leaves. This is the duplicate-leaf pattern behind CVE-2012-2459, where two different leaf lists can share a root. A production log should use a domain-separated, tree-size-bound construction (for example RFC 6962) and verify consistency proofs.
2. **Symmetric HMAC endorsements.** `endorsement()` (lines 132-133) uses HMAC-SHA256 with a shared secret, so anyone who can verify an endorsement can also forge one. Production endorsements need asymmetric signatures with managed keys, rotation and revocation.
3. **Unsigned `authorize()` dictionaries.** `authorize()` (lines 148-155) trusts an in-memory dict (`human_approved`, `revoked`, `expires_at`, `action`, `scopes`) with no approver identity, signature or replay protection. A production authorization must be a signed, identity-bound approval that is verified fail-closed before execution.

Passing these tests shows only that the reference model follows its own rules; it is not evidence that a production port is secure.

## Acceptance rule

Do not mark the production EIA-DLT workstream complete until the reference tests pass, production integration tests exist for the deployed components, limitations are documented, and an independent reviewer has examined the evidence. A missing production component is INCONCLUSIVE, not PASS.
