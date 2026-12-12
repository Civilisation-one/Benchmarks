# NIST CODATA reference constants

**Track:** BENCH-REF-001  
**Status:** PLANNED

## Purpose

Use the NIST/CODATA recommended values of fundamental physical constants as a reference-data validation track. The initial objective is to test data ingestion, numerical precision, unit handling, significant figures, and uncertainty propagation.

Primary source: https://physics.nist.gov/constants

## Important limitation

This is not a discovery benchmark and does not test whether a proposed theory explains the constants. Matching a published constant is a data/reference check. Any theory-level test must specify an independently derived prediction before comparing it with the reference value.

## Required data manifest

For each constant, record:

- CODATA edition/release and retrieval date;
- constant name and symbol;
- recommended numerical value;
- unit;
- standard uncertainty, where supplied;
- exact source representation and parsed representation;
- precision and rounding policy;
- source URL and downloaded-file checksum.

## Planned checks

1. Parse and round-trip the source values without silent precision loss.
2. Verify dimensional units.
3. Compare numerical values using a declared tolerance consistent with source precision.
4. Test uncertainty representation and propagation.
5. Confirm reproducibility from the archived manifest.

No numerical result is claimed until a specific CODATA release is downloaded, versioned, and tested.
