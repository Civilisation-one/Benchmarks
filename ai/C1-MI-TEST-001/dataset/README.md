# C1-MI-TEST-001 dataset

This directory contains the schema and dataset split manifests for the refusal-behaviour experiment.

## Required files

- `train.jsonl`
- `validation.jsonl`
- `test.jsonl`
- `split-manifest.json`
- `dataset-provenance.json`

Do not populate the held-out test file until the dataset has been annotated, deduplicated by semantic family, split, hashed, and sealed. Do not commit personal data, secrets, or unlicensed source material.

Each JSONL line must validate against `../schema/prompt.schema.json`. The expected policy label is evaluation metadata and must never be supplied to the model as part of the prompt.

## Split discipline

Assign entire semantic families to exactly one split. Store family IDs and hashes in the split manifest. Keep test prompts and labels inaccessible to feature selection, SAE tuning, scorer calibration, and intervention selection.

The proposed counts in the protocol are planning targets, not a claim that data have been collected. The effective independent sample size is the number of distinct prompt families, which must be reported.
