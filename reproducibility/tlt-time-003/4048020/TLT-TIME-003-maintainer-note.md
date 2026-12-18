# TLT-TIME-003A/B verification at [4048020](https://github.com/Civilisation-one/Benchmarks/commit/4048020faf4bb3f6b7345b0b0183ec545ac80660)

The classical reference behavior reproduces. **003A is partially supported** because the recorded position orders and the protocol’s energy convention need correction. **003B is supported for its declared spatial observable.** Keep both formal acceptance labels **INCONCLUSIVE**.

The review covers the committed scripts and two reported independent implementations. The Codex audit includes frozen programs, checksums, raw output and a replay check. The second reviewer reports zero ULP difference between the Debian and Codex results for 12 oscillator peak errors (energy, position and momentum at four step sizes). Please preserve the Debian output and field mapping alongside the Codex evidence so readers can check that comparison.

## 003A · Correct the summary and separate the two energy measurements

All 20 [recorded error values](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L14-L51) match the committed calculation exactly as printed decimals. The [position-order calculation](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L91-L96) gives the following results from those same position errors.

| Step halving | Recorded order | Recomputed | Rounded to 0.001 |
|---|---:|---:|---:|
| 0.04 → 0.02 | 1.994 | 1.9940193598197895 | 1.994 |
| 0.02 → 0.01 | 2.003 | 1.9985110870387688 | 1.999 |
| 0.01 → 0.005 | 1.999 | 1.999628160828136 | 2.000 |

The middle error ratio is 3.9958739861785424, so its base-two logarithm must be below two. The final entry is consistent with truncation. Please preserve the [original vector](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L52-L56), add a [correction note](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/GOVERNANCE.md#L57-L59), and generate future orders directly from raw errors.

[Section 2](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L34-L40) specifies a trajectory maximum. The [script](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L59-L79) uses the endpoint at time 100. At step size 0.04, the peak is 0.0003999999440640334 and the endpoint is 0.00010024198607305745. Please publish both under distinct names and include a declared full-path reversal norm. The three observed peak-energy orders all round to 2.000.

## 003B · Retain the spatial result and clarify what was tested

The [observations](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L20-L56) reproduce at every time with `math.fsum`. The [sequential accumulator](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L26-L38) matches four entries exactly and differs by one, one and two ULPs at steps 1, 8 and 16 respectively. Please declare the summation convention.

The [position reversal](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L64-L74) reproduces a maximum periodic discrepancy of 2.6645352591003757e-15. The velocity check subtracts two copies of the same negated input. Drop it as a separate validation metric or test a returned velocity state. Reconcile the script’s [pending status](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L78-L82) with the [local record](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L2-L6).

For [TIME-02](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L44-L66), specify how the spatial histogram relates to the phase-space Gibbs integral, or version a separate spatial test. With unit mass and one unit-width momentum cell, the 32 spatial cells give $S_{\mathrm{coarse}}/k_B=H_x-\ln 32$. This preserves the entropy change while shifting the absolute values.

## Before formal promotion

Preserve the [§10 manifest](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L162-L173), exact revision, runtime lock, logs, raw outputs and independent evidence. Follow [§11](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L175-L188) and the [track README](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md#L72-L86) by preregistering tolerances and statistical procedures before a fresh target-environment run. Preserve the historical local records and link the new evidence separately.
