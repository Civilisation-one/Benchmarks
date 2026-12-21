# Debian comparison — TLT-TIME-003A peak metrics

Companion evidence for the independent audit in this directory. The maintainer note
requests that the Debian comparison and its field mapping be preserved alongside the
Codex evidence. This bundle contains the Debian-side program, its raw output, and the
metric-level comparison.

## Provenance

- Executed 2026-12-18 on CPython 3.11.2 (Debian 12, GCC 12.2.0, glibc 2.36),
  standard library only. Fresh run for this bundle; not archived output.
- The program was written from protocol §2 and the 003A configuration alone
  (unit mass and frequency, x0=1, p0=0, velocity-Verlet kick–drift–kick,
  N=round(100/h)), without reference to `oscillator_reference.py` or the Codex
  audit code.
- The recorded JSON contains no peak (trajectory-maximum) metrics, so a peak
  computation cannot be derived from the recorded values; it is
  source-independent by construction.

## Result

All 12 peak metrics — relative energy, absolute position, absolute momentum at each
of the four step sizes — agree with zero ULP difference between the Codex frozen
values (`frozen/A.txt`, CPython 3.12.16 / Clang 23.1.3 / glibc 2.41) and a fresh
Debian execution (`debian_output.txt`). Values are also string-identical under
Python's shortest round-trip repr.

| h | metric | Codex frozen (3.12.16/Clang) | Debian fresh (3.11.2/GCC) | ΔULP |
|---|---|---|---|---|
| `0.04` | Hmax(relE) | `0.0003999999440640334` | `0.0003999999440640334` | +0 |
| `0.04` | Xmax(x_err) | `0.006598476828875408` | `0.006598476828875408` | +0 |
| `0.04` | Pmax(p_err) | `0.006494184521409964` | `0.006494184521409964` | +0 |
| `0.02` | Hmax(relE) | `9.999999998755449e-05` | `9.999999998755449e-05` | +0 |
| `0.02` | Xmax(x_err) | `0.0016494070157518606` | `0.0016494070157518606` | +0 |
| `0.02` | Pmax(p_err) | `0.0016234650364576782` | `0.0016234650364576782` | +0 |
| `0.01` | Hmax(relE) | `2.499999852467738e-05` | `2.499999852467738e-05` | +0 |
| `0.01` | Xmax(x_err) | `0.0004123588622077963` | `0.0004123588622077963` | +0 |
| `0.01` | Pmax(p_err) | `0.00040587542337590377` | `0.00040587542337590377` | +0 |
| `0.005` | Hmax(relE) | `6.249999978447107e-06` | `6.249999978447107e-06` | +0 |
| `0.005` | Xmax(x_err) | `0.00010308900520079184` | `0.00010308900520079184` | +0 |
| `0.005` | Pmax(p_err) | `0.00010146865431542862` | `0.00010146865431542862` | +0 |

## Field mapping

| Debian output | A.txt column | Meaning |
|---|---|---|
| `relE` | `Hmax` | max over full steps of \|H_n−H0\|/\|H0\| |
| `x_err` | `Xmax` | max over full steps of \|x_n−cos t_n\| |
| `p_err` | `Pmax` | max over full steps of \|p_n+sin t_n\| |

The recorded JSON's `relative_energy_error` column is the endpoint value (`Hend`),
not the trajectory maximum; see the maintainer note's §2 seam.

## Check method

Equality was compared as float64 values via `math.ulp` distance, not as strings:

```python
ulp_delta = (a - b) / math.ulp(b)   # 0.0 for all 12 metrics
```

## Declared limits

- One fresh run per step size; no repetition statistics.
- No third-party timestamp; run time attested by the accompanying commit only.
- Endpoint and reversal metrics were not part of this comparison; the Codex audit
  covers them and its replay bundle reproduces them offline.
