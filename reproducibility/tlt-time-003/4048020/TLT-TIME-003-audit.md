# Independent audit of TLT-TIME-003A and 003B

**18 December 2026** · [Civilisation-one/Benchmarks at 4048020faf4b](https://github.com/Civilisation-one/Benchmarks/commit/4048020faf4bb3f6b7345b0b0183ec545ac80660) · Protocol revision 2026-12-16

| Recorded row | Independent verdict | Basis |
|---|---|---|
| 003A | **PARTIALLY SUPPORTED** | All 20 individual errors match the endpoint calculation. Two of three position orders fail at the printed precision. Peak energy and reversal along the path are missing. See [A L14–60](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L14-L60) and [TIME-01 L34–40](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L34-L40). |
| 003B | **SUPPORTED** for the declared spatial result | All seven independent entropies and bin counts match. The reversal is accurate to roundoff. The phase-space entropy test remains open. See [B L15–66](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L15-L66) and [TIME-02 L44–66](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L44-L66). |

The verdicts concern numerical reproducibility. Formal acceptance remains **INCONCLUSIVE** for both rows under [protocol §11](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L175-L188) and [the benchmark README L72–79](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md#L72-L79). I found identifiable errors in aggregation and reporting. The computations do not identify the original execution history or anyone’s intent.

## Evidence and order of work

1. I used the supplied TIME-01 equations, the 003A configuration and the requested step sizes. I wrote and ran the independent oscillator before any repository access. I saved the output and source, computed SHA-256 digests and made the files read-only.
2. Next I used the supplied 003B ensemble, seed, times and bin count. I chose unit time per step, Python’s `random.Random`, all positions followed by all velocities, direct propagation from the initial state, and `math.fsum`. I froze that run the same way before fetching either script. The results were visible in the prompt throughout, so this is source-independent replication with a recorded order of work, without blinding or a third-party timestamp.
3. I resolved GitHub `main` to `4048020faf4bb3f6b7345b0b0183ec545ac80660` and obtained the files by path at that commit. I checked Git blob IDs against the retrieved bytes and compared the two transcribed JSONs with the pinned files. Both matched, including the numeric spellings. I then executed the two scripts without source changes. The pinned commit identifies this audit’s inputs. Neither local record gives the commit used for its original run ([A L1–14](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L1-L14), [B L1–19](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L1-L19), [§10](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L162-L173)).
4. I checked the full forward trajectories, decimal fields, convergence calculations, summation methods, periodic distances and label differences. The appendices give the full Python code and unrounded output. The companion archive contains both unified diffs and a replay program.

| Frozen file | SHA-256 |
|---|---|
| frozen/independent_A.py | `a2b6f35150bb4fc7593fb0c2ad836fe937071a4bbe5101457d8ae3940e528ddc` |
| frozen/A.txt | `af229e7d979cd1f5f1aae194e098195cf1155fee5026968bfa18ca51e01674a9` |
| frozen/independent_B.py | `6860aaec21a11cab2a4a1be9c2f6f7251ee1613c08ac267b1e1c467c8227f607` |
| frozen/B.txt | `c861a88992455be9e2020e44e618f7df1e6f44a8e896bb0e1a8862a0841c6223` |

**Runtime.** CPython 3.12.16, Linux x86_64, glibc 2.41, Clang 23.1.3 build. Binary64 float, 53 significand bits, machine epsilon 2.220446049250313e-16. Only the Python standard library was used. The comparison used decimal 1.70 with libmpdec 4.0.0. No NumPy or SciPy. See the first two lines of A stdout, the last line of `checks.txt` and the runtime output in the appendices.

## 1. Independent oscillator

For unit mass, frequency and initial amplitude with zero initial momentum, the analytic state is $(\cos t,-\sin t)$ and $H_0=0.5$. I used kick–drift–kick with $N=\operatorname{round}(100/h)$, checked $Nh=100$, and sampled full steps $n=0,\ldots,N$ at $t_n=nh$. See [protocol §2](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L13-L40), [A.config_family](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L7-L13) and `independent_A.py` L4–27.

- **Peak errors** are separate maxima of $|H_n-H_0|/|H_0|$, $|x_n-\cos t_n|$, and $|p_n+\sin t_n|$ over all samples. The maxima may occur at different times.
- **Endpoint errors** evaluate the same expressions once at $t_N=100$. There is no RMS average or normalization of position or momentum.
- **Orders** use $\log_2(e_h/e_{h/2})$ for each of the six forward metrics. The reversal errors measure cancellation near roundoff. No convergence order is inferred from them.
- **Reversal** starts at $(x_N,-p_N)$ and takes another $N$ positive steps. At elapsed time 200 the two absolute residuals are $|x'_N-x_0|$ and $|p'_N+p_0|$. The path norm is $\max_{0\le j\le N}\max(|x'_j-x_{N-j}|,|p'_j+p_{N-j}|)$ in these unit coordinates. At $j=0$ it is zero by construction. See `independent_A.py` L29–35.

### Full-step maxima

| h | N | Relative energy | Absolute position | Absolute momentum |
|---:|---:|---:|---:|---:|
| 0.04 | 2500 | 0.0003999999440640334 | 0.006598476828875408 | 0.006494184521409964 |
| 0.02 | 5000 | 9.999999998755449e-05 | 0.0016494070157518606 | 0.0016234650364576782 |
| 0.01 | 10000 | 2.499999852467738e-05 | 0.0004123588622077963 | 0.00040587542337590377 |
| 0.005 | 20000 | 6.249999978447107e-06 | 0.00010308900520079184 | 0.00010146865431542862 |

### Endpoint and return errors

| h | Relative energy at 100 | Absolute x at 100 | Absolute p at 100 | Return x | Return p | Path norm |
|---:|---:|---:|---:|---:|---:|---:|
| 0.04 | 0.00010024198607305745 | 0.0033571842336540536 | 0.005861172418826666 | 1.5543122344752192e-15 | 4.40619762898109e-16 | 4.3298697960381105e-15 |
| 0.02 | 2.5495195760893985e-05 | 0.0008427825514799592 | 0.00146321249651149 | 1.2212453270876722e-15 | 1.7399276464047375e-15 | 2.886579864025407e-15 |
| 0.01 | 6.401059237770568e-06 | 0.00021091319555999188 | 0.00036567263644793346 | 2.220446049250313e-16 | 9.194034422677078e-17 | 2.3314683517128287e-15 |
| 0.005 | 1.6019699982106061e-06 | 5.274189079496061e-05 | 9.140999661327864e-05 | 3.552713678800501e-15 | 8.083811398051921e-16 | 4.773959005888173e-15 |

### Observed orders for each halving

| h to h/2 | Peak H | Peak x | Peak p | End H | End x | End p |
|---|---:|---:|---:|---:|---:|---:|
| 0.04 → 0.02 | 1.9999997984331825 | 2.0001855866288287 | 2.000072062431514 | 1.975189583233201 | 1.9940193598197893 | 2.002049976362697 |
| 0.02 → 0.01 | 2.000000084958077 | 1.999975130511396 | 1.9999674250198496 | 1.9938428505067038 | 1.9985110870387688 | 2.000514723633751 |
| 0.01 → 0.005 | 1.9999999198374525 | 2.000009941084978 | 2.0000028653572777 | 1.9984635307779652 | 1.999628160828136 | 2.000128820381781 |

These are the frozen numbers from `A.txt`. The endpoint energy ratios on halving were 3.9317990343425584, 3.982965133404036 and 3.9957422704048917. The position ratios were 3.983452466782454, 3.9958739861785424 and 3.998969175753256. These support all three qualitative observations in [A.assessment L57–60](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L57-L60).

## 2. Committed oscillator and protocol comparison

**The JSON does not reproduce exactly.** The two shapes differ. The script has a separate baseline equal to the third sweep entry, per-entry configurations, initial and final energies, states and nested error objects. The record has a configuration family, flat errors, an execution note, an assessment and a different interpretation. See [oscillator L55–80](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L55-L80), [L83–114](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L83-L114) and [A L1–64](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L1-L64).

| Recorded key in each sweep row | Script key | Exact decimal matches |
|---|---|---:|
| dt, steps | config.dt, config.steps | 8/8 |
| relative_energy_error | relative_energy_error | 4/4 |
| x_abs_error, p_abs_error | final_state_absolute_error.x, .p | 8/8 |
| reversal_x_error, reversal_p_error | time_reversal_return_error.x_vs_initial_x, .p_vs_negative_initial_p | 8/8 |

I parsed printed decimals directly with `Decimal`. All 28 mapped differences are exactly zero. Each row agrees with the shared configuration by value. Five of the 28 quantities change only their decimal notation, listed individually in `diagnostics.txt`. The separate `observed_position_error_order_per_halving` vector fails as follows. Differences are exact subtractions of the printed decimals.

| h to h/2 | Recorded | Committed | Committed − recorded | Committed to 0.001 |
|---|---:|---:|---:|---:|
| 0.04 → 0.02 | 1.994 | 1.9940193598197895 | +0.0000193598197895 | 1.994 |
| 0.02 → 0.01 | 2.003 | 1.9985110870387688 | −0.0044889129612312 | **1.999** |
| 0.01 → 0.005 | 1.999 | 1.999628160828136 | +0.000628160828136 | **2.000** |

[Oscillator L91–96](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L91-L96) uses `math.log(ratio, 2.0)`. Applying that formula to [the recorded x errors](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L14-L56) reproduces each script order. My `math.log2` returns 1.9940193598197893 on the first pair, one representable float below 1.9940193598197895. The remaining two agree exactly with the script. The middle x ratio of 3.9958739861785424 is **below four**, so its order must be **below two**. No ordinary rounding yields 2.003. The last number would be consistent with truncation alone. A summary or transcription error is plausible. The incorrect values cannot be localized further without the original analysis log.

### Where the methods agree and differ

- **Integration and analytic state.** My force update uses $-m\omega^2x$ directly. [Oscillator L28–42](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L28-L42) uses acceleration times mass. [L45–52](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L45-L52) derives amplitude and phase, giving 1 and 0 here. I compared both coordinates at every forward sample including the initial state. All four mismatch counts were 0 in `checks.txt`.
- **Energy.** [TIME-01 L34–40](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L34-L40) requests a maximum. [Oscillator L59–75](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L59-L75) computes the endpoint magnitude divided by $\max(|H_0|,10^{-300})$. That floor makes no difference for 0.5. The endpoint aggregation fully explains the discrepancy. The peak is 3.990343365428824, 3.9223075957290865, 3.90560336907375 and 3.9014463350926243 times the recorded value in decreasing h order. The maximum indices are 589, 1021, 9896 and 19792 (t = 23.56, 20.42, 98.96 and 98.96 to two decimals, `checks.txt`).
- **Analytic cross-check.** Substituting the two half kicks and drift of `independent_A.py` L6–9 shows that the exact-arithmetic update preserves $p^2+(1-h^2/4)x^2=1-h^2/4$ for this start. Consequently $|H_n-H_0|/H_0=(h^2/4)(1-x_n^2)$. Peaks approach $h^2/4$ near a zero of x. Evaluating only at 100 misses those peaks.
- **Reversal.** The momentum flip and the target $(x_0,-p_0)$ are correct ([L65–79](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L65-L79), [TIME-04](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L93-L97)). The two return components neither test the intermediate trajectory nor declare a trajectory norm. §2 leaves the norm open. The numerical check above supplies one.
- **Extra metrics.** §2 specifies no maxima for analytic x or p and no particular convergence estimator. The endpoint comparisons and the baseline are useful additions. Their time should be named in the record. The order error is internal to the record, independent of the protocol issue.

## 3. Free streaming and entropy

**Pre-fetch implementation.** The independent source draws 50,000 positions on [0, 0.25) and then 50,000 velocities on [−0.5, 0.5) using seed 20261216. In continuum sampling the omitted upper endpoints have probability zero. For each listed integer time it computes $x_t=(x_0+tv)\bmod 1$, counts the occupied half-open bins $[i/32,(i+1)/32)$, and evaluates $H_x=-\sum_{c_i>0}(c_i/N)\ln(c_i/N)$ in nats. It does not chain the observations. These choices agree with [mixing L14–18](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L14-L18), [L26–62](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L26-L62) and [the benchmark README L40–50](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md#L40-L50). The seed and supports alone in [B L5–19](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L5-L19) would not fix the generator, draw order or summation order.

| Step | Occupied, all three | Independent = recorded H | Committed H | Printed decimal Δ | Binary64 Δ in ULPs |
|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 2.07942372435472 | 2.07942372435472 | 0 | 0 |
| 1 | 32 | 3.46534779206963 | 3.4653477920696294 | −6e−16 | −1 |
| 2 | 32 | 3.465564840202708 | 3.465564840202708 | 0 | 0 |
| 4 | 32 | 3.4653211762855194 | 3.4653211762855194 | 0 | 0 |
| 8 | 32 | 3.4654644201721454 | 3.465464420172145 | −4e−16 | −1 |
| 16 | 32 | 3.46539720674358 | 3.465397206743579 | −1e−15 | −2 |
| 32 | 32 | 3.4653393227573934 | 3.4653393227573934 | 0 | 0 |

The sign is committed minus recorded. The fifth column uses the printed decimal strings. The sixth uses binary floats divided by the spacing at the recorded value. With identical positions and identical entropy terms, `math.fsum` returns every recorded value and sequential accumulation returns every committed value. At 1 and 8, the float differences are −4.440892098500626e-16. At 16 the difference is −8.881784197001252e-16. This controlled test explains the scale and sign of all three mismatches without requiring a different RNG. It does not establish how the original author computed the row. See [mixing L26–38](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L26-L38), [B.observations](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L20-L56) and `compare.py` under “B”.

### Physical checks

**Fine-grained conservation.** With the explicit unit convention $m=1$, $p=v$ and $H=p^2/2$, the shear has derivative $\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$ with determinant 1. Its inverse subtracts $tp$ modulo 1. The density is advected, $f_t(x,p)=f_0((x-tp)\bmod1,p)$. The density remains constant along trajectories and can change at fixed x and p. For independent uniform draws, the normalized density is 4 on area 1/4. Using dimensionless $dx\,dp$, $S_{\rm fine}/k_B=-\ln 4=-1.3862943611198906$ at every t. The value depends on the reference volume, while the conservation statement does not. This is an analytic check of [B.information_accounting](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L63-L67) against [protocol L48–60](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L48-L60). The program evaluates $\ln(50000)=10.819778284410283$ from the number of labels ([mixing L76–77](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L76-L77), [L98–102](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L98-L102)). That number would stay constant even if their coordinates were scrambled. It supplies no empirical check of the Gibbs integral.

**Spatial plateau.** Initially, eight equal bins intersect the support with positive measure, giving $H_x=\ln8=2.0794415416798357$ in the continuum. At every positive integer t, $tv$ is uniform over an interval of integer length t. Modulo one this is exactly uniform, even conditional on $x_0$. Hence $H_x=\ln32=3.4657359027997265$ already at step 1, a rise of $\ln4$. At fixed v the position still occupies a translated quarter-ring. The position–velocity correlations remain available in the joint state. Invariance of v also precludes full phase-space mixing in the strict sense. This explains [B L20–56](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L20-L56) without invoking an interacting gas, monotonic entropy production or new physics.

**Finite sample.** The measured positive-time deficits are 0.00017106259701860083 to 0.00041472651420715323 nats, and entropy falls between 2 and 4. For K equally likely bins, expanding entropy about $1/K$ gives a leading deficit $(K/2)\sum_i(\hat p_i-1/K)^2$. Summing the binomial variances gives mean deficit $(K-1)/(2N)$, or 0.00031 nats for K = 32 and N = 50,000. This is a scale check only. The six times reuse one sample, so they are not independent replicates. See `checks.txt` lines beginning with 0 through 32 in block B and [mixing L48–57](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L48-L57).

**Protocol scope.** [TIME-02](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L44-L66) calls for the Hamiltonian and run conventions, a fixed phase-space coarse density and its Gibbs integral. The record explicitly labels a spatial marginal. The script and README give the unit ring, draw rule, direct map and an implicit unit step. The displayed Hamiltonian, mass or momentum convention, phase-space cell measure and normalization are absent from the row. A minimal bridge is available. Declare one momentum cell covering the full unit support and 32 equal x cells. For each cell of volume $\Delta\Gamma=1/32$, set $\bar f_i=p_i/\Delta\Gamma$. Then

$$
 S_{\rm coarse}/k_B=-\sum_i p_i\ln(p_i/\Delta\Gamma)=H_x-\ln32.
$$

This particular partition has the same rise, with different absolute entropies. In the continuum those values are $-\ln4$ and 0. The sample estimates for that optional partition are printed by `diagnostics.py`. Other momentum partitions can give different changes. The protocol does not demand multiple momentum bins. The bridge is my interpretation, absent from the published metric definition ([B L15–19](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L15-L19)). Nor does §3 prescribe a numerical estimator of fine entropy. The authors could explicitly use the analytic proof for that part.

### Reversal, finite precision and the scope of the check

After 32 unit times, I kept the same particle ordering, negated each velocity, evolved for 32 more and took the maximum unsigned shortest distance around the unit circle at elapsed time 64. For velocity, I used $\max_i|v'_i+v_i|$. The independent periodic formula is $|\operatorname{remainder}(a-b,1)|$. The script uses $|((a-b+0.5)\bmod1)-0.5|$ ([L21–23](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L21-L23)). The two real-valued expressions agree in exact arithmetic.

| Quantity | Independent | Committed | Recorded |
|---|---:|---:|---:|
| Maximum periodic return error | 2.6367796834847468e-15 | 2.6645352591003757e-15 | 2.6645352591003757e-15 |
| Maximum velocity reversal error | 0.0 | 0.0 | 0 |

Using the very same recovered coordinates, changing only the distance formula shifts the reported maximum by 2.7755575615628914e-17. The position check is meaningful. The velocity check compares a negated vector to the same negation calculated again. The propagator returns only positions ([mixing L41–44](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L41-L44), [L64–74](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L64-L74)). Zero is guaranteed here, and supplies no independent validation of a velocity integrator.

The wording about the “exact sampled microstate” in [B L63–66](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L63-L66) fits the mathematical flow. The floating-point map has weaker guarantees. In `checks.txt`, 47,694 of 50,000 stored positions changed numerically on return. In `diagnostics.txt`, with the first velocity 0.16141086509134517, two distinct possible positions 0.019050587787093315 and 0.019050587787093343 yield the identical final float 0.18419827071013906 after 32 units. The second position is a constructed neighbor, not a claim that both appeared in the sample. The script retains a separate initial array. None of this contradicts Liouville conservation or roundoff-scale accuracy.

## 4. Labels and promotion

| Issue | Audit finding and source |
|---|---|
| A execution status | [A L2–6](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L2-L6) limits the assertion to local evaluation of the equations and routine. [Oscillator L98–109](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L98-L109) emits the same status. The wrapper, derived orders and lack of original logs prevent treating the row as verbatim script output. |
| B execution status | [B L2–6](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L2-L6) and [L68–76](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L68-L76) describe local execution and pending CI or independent reproduction. The executed script literally emits `REFERENCE_EXECUTION_PENDING` ([L78–82](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L78-L82)), omits `execution_note` and replaces the fifth limit by the absence of preregistration ([L103–110](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py#L103-L110)). Its acceptance still matches. These are hard-coded labels and cannot authenticate historical execution. |
| What is pending | [A.assessment.acceptance](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L57-L61) names preregistered tolerances, target-environment execution of committed source and independent reproduction. [B L73–76](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L73-L76) mentions GitHub Actions and independent reproduction. [Benchmark README L72–86](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md#L72-L86) makes the missing thresholds and preservation requirements explicit for both. |
| B interpretation limits | [B L68–74](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L68-L74) correctly limits the metric to a spatial partition, restricts the empirical rise to the sampled setup, identifies free streaming, separates loss of access from dynamical destruction, and distinguishes local from CI or independent evidence. The seed-specific language is conservative. The integer-time plateau follows analytically for the continuous ensemble. |
| Claim boundary | [A.interpretation](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json#L63-L63), [B.interpretation_limits](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L68-L74) and [README L74–78](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md#L74-L78) stay within classical reference claims. Neither row supplies a TLT clock, action, generator, distinguishing prediction or physical measurement. See [§1](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L7-L11) and [§12](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L190-L192). |
| Draft status | [Protocol L1–9](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L1-L9) is marked draft and unexecuted. [Benchmark README L5–8](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md#L5-L8) and [L29–32](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md#L29-L32) record local components. These statements are compatible if “unexecuted” refers to the formal protocol. A link and scope qualifier would remove the ambiguity. |

**What the rules actually require.** [GOVERNANCE §2](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/GOVERNANCE.md#L7-L20) requires advance declaration of inputs, implementation, environment, metrics and aggregation, thresholds, repetitions and uncertainty. [§§4–5](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/GOVERNANCE.md#L42-L51) requires new specification versions for changes after viewing results, all predeclared primary criteria and required artifacts for PASS, a violated decisive predeclared criterion for FAIL, and bars post-hoc threshold selection. [§7](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/GOVERNANCE.md#L57-L59) recommends another reviewer where feasible and requires links to specification, revision, dataset manifest, configuration, raw output and analysis. [Root README L18–28](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/README.md#L18-L28) requires a reproducible run record and accessible artifacts.

**CI and independent review are distinct.** GOVERNANCE does not prescribe GitHub Actions or universally mandate a second implementation. [The track README](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md#L72-L86) asks to preserve independent reproduction before promotion and to execute committed scripts in the target environment. [B.execution_note](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json#L73-L76) names Actions explicitly. CI is a sensible route to that evidence. [§12](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L190-L192) separately requires independent reproduction for a TLT-specific result. This audit supplies an independent local calculation and pinned source execution. It cannot retroactively preregister tolerances, certify a designated runner, prove the status of all prior CI runs, or constitute repository review.

### Prioritized corrections

1. **003A.** Publish both peak and endpoint energy with distinct names, the trajectory norm, and explicit endpoint x/p definitions. Generate all orders from raw errors in one script and test the summary against [L91–96](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py#L91-L96). Correct the displayed orders to 1.994, 1.999 and 2.000, preserving a correction history.
2. **003B.** State the unit Hamiltonian, distribution, RNG and draw order, time unit, partition measure and summation convention. Either implement the integral of [§3 L60–66](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L60-L66) or version a dedicated spatial-marginal test. Document the Liouville proof, qualify finite arithmetic, and identify the velocity check as an identity or return the evolved state independently.
3. **Both records.** Preserve the original records as local observations, generate summaries from frozen stdout, put runner provenance outside the solver and reconcile B’s status. Link the version, source, synthetic input manifest, precision, runtime lock, logs, raw output, denominators, uncertainty treatment, exclusions, limitations, review and corrections under [§10](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L162-L173) and [GOVERNANCE §7](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/GOVERNANCE.md#L57-L59). Mark inapplicable items explicitly. Neither record links the full chain.
4. **Before new confirmatory runs.** Version changes and preregister A’s analytic, energy and reversal criteria. For B, specify the proof or numerical gate for fine conservation, partition, observation times, reversal tolerance, finite-sample acceptance rule, seeds and repetitions. Run pinned source in the designated environment, archive the CI output if used, and retain reviewed independent reproduction. See [§11](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md#L175-L188), [GOVERNANCE L42–51](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/GOVERNANCE.md#L42-L51) and [track README L72–86](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md#L72-L86).

The substantive discrepancies are the oscillator summary and the scope of each protocol metric. Small binary64 differences in B have direct computational explanations. The records support classical behavior within the limits above. These results alone do not resolve the provenance of the historic runs.

---

## Appendix A · Independent programs and frozen stdout

These files were completed before repository retrieval. The full-step maxima, endpoint errors, six halving orders and three reversal diagnostics are printed in the order given by the header. The first row has no prior step size.

### frozen/independent_A.py

```python
import math, platform, sys
print(sys.version)
print(platform.system(), platform.machine(), platform.libc_ver(), sys.float_info.mant_dig)
m, w, x0, p0, T = 1., 1., 1., 0., 100.

def advance(x, p, h):
    q = p - (h/2)*m*w*w*x
    y = x + h*q/m
    return y, q - (h/2)*m*w*w*y

def energy(x, p):
    return p*p/(2*m) + m*w*w*x*x/2

E0 = energy(x0, p0)
print("h N Hmax Xmax Pmax Hend Xend Pend | orders same sequence | Rx Rp Rpath_inf")
prev = None
for h in (.04, .02, .01, .005):
    n = round(T/h)
    assert n*h == T
    traj = [(x0, p0)]
    for _ in range(n):
        traj.append(advance(*traj[-1], h))
    err = [(abs(energy(x,p)-E0)/abs(E0),
            abs(x-math.cos(w*(i*h))), abs(p+math.sin(w*(i*h))))
           for i,(x,p) in enumerate(traj)]
    e = (*map(max, zip(*err)), *err[-1])
    orders = [math.log2(a/b) for a,b in zip(prev,e)] if prev else []
    prev = e
    x, p = traj[-1]
    p = -p
    path = 0.
    for u,v in reversed(traj[:-1]):
        x,p = advance(x,p,h)
        path = max(path, abs(x-u), abs(p+v))
    print(h,n,*e,"|",*orders,"|",abs(x-x0),abs(p+p0),path)
```

### frozen/A.txt

```text
3.12.16 (main, Dec  8 2026, 22:30:23) [Clang 23.1.3 ]
Linux x86_64 ('glibc', '2.41') 53
h N Hmax Xmax Pmax Hend Xend Pend | orders same sequence | Rx Rp Rpath_inf
0.04 2500 0.0003999999440640334 0.006598476828875408 0.006494184521409964 0.00010024198607305745 0.0033571842336540536 0.005861172418826666 | | 1.5543122344752192e-15 4.40619762898109e-16 4.3298697960381105e-15
0.02 5000 9.999999998755449e-05 0.0016494070157518606 0.0016234650364576782 2.5495195760893985e-05 0.0008427825514799592 0.00146321249651149 | 1.9999997984331825 2.0001855866288287 2.000072062431514 1.975189583233201 1.9940193598197893 2.002049976362697 | 1.2212453270876722e-15 1.7399276464047375e-15 2.886579864025407e-15
0.01 10000 2.499999852467738e-05 0.0004123588622077963 0.00040587542337590377 6.401059237770568e-06 0.00021091319555999188 0.00036567263644793346 | 2.000000084958077 1.999975130511396 1.9999674250198496 1.9938428505067038 1.9985110870387688 2.000514723633751 | 2.220446049250313e-16 9.194034422677078e-17 2.3314683517128287e-15
0.005 20000 6.249999978447107e-06 0.00010308900520079184 0.00010146865431542862 1.6019699982106061e-06 5.274189079496061e-05 9.140999661327864e-05 | 1.9999999198374525 2.000009941084978 2.0000028653572777 1.9984635307779652 1.999628160828136 2.000128820381781 | 3.552713678800501e-15 8.083811398051921e-16 4.773959005888173e-15
```

### frozen/independent_B.py

```python
import math, random
N, K = 50000, 32
rng = random.Random(20261216)
x = [rng.random()/4 for _ in range(N)]
v = [rng.random()-.5 for _ in range(N)]

def stream(pos, vel, t):
    return [(a+t*b)%1.0 for a,b in zip(pos,vel)]

def observe(pos):
    counts = [0]*K
    for a in pos:
        counts[int(K*a)%K] += 1
    probs = [c/N for c in counts if c]
    return len(probs), -math.fsum(q*math.log(q) for q in probs)

print("t occupied H_nats")
for t in (0,1,2,4,8,16,32):
    y = stream(x, v, t)
    print(t,*observe(y))
rv = [-b for b in v]
z = stream(y, rv, 32)
print("return_x return_v",max(abs(math.remainder(a-c,1.)) for a,c in zip(z,x)),
      max(abs(b+d) for b,d in zip(v,rv)))
print("ln8 ln32 lnN",math.log(8),math.log(32),math.log(N))
```

### frozen/B.txt

```text
t occupied H_nats
0 8 2.07942372435472
1 32 3.46534779206963
2 32 3.465564840202708
4 32 3.4653211762855194
8 32 3.4654644201721454
16 32 3.46539720674358
32 32 3.4653393227573934
return_x return_v 2.6367796834847468e-15 0.0
ln8 ln32 lnN 2.0794415416798357 3.4657359027997265 10.819778284410283
```

## Appendix B · GitHub source and exact output

The copies below identify the code executed for this audit. Both are from [Civilisation-one/Benchmarks at 4048020faf4bb3f6b7345b0b0183ec545ac80660](https://github.com/Civilisation-one/Benchmarks/tree/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003). The companion archive includes the script bytes in `snapshot/` with the original relative paths. The documentation and original row links point to the same commit.

| Inspected artifact | Git blob ID |
|---|---|
| [scientific/tlt-time-003/oscillator_reference.py](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/oscillator_reference.py) | `2501eca3502f2ddc3f0735eaa38acec399177f82` |
| [scientific/tlt-time-003/mixing_reference.py](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/mixing_reference.py) | `16dd3e90ca4a7bbeb7b263a09d529cd95ed163ed` |
| [GOVERNANCE.md](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/GOVERNANCE.md) | `2033e54b920d4ff40099b81f4ae91a6e8098df1b` |
| [README.md](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/README.md) | `0ce706166fef212523ba11d57f833d5b1b2f6aa7` |
| [protocols/TLT-TIME-003.md](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/protocols/TLT-TIME-003.md) | `927ab9c8cc6278dd57510fcefeff32065402a34f` |
| [results/TLT-TIME-003A-local-reference-2026-12-16.json](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003A-local-reference-2026-12-16.json) | `10f2f74f5aed61d34fdc7e9122e55b4c56d08bcf` |
| [results/TLT-TIME-003B-local-reference-2026-12-16.json](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/results/TLT-TIME-003B-local-reference-2026-12-16.json) | `cf2a122bd97f42ba06af70b9e716448858b7a590` |
| [scientific/tlt-time-003/README.md](https://github.com/Civilisation-one/Benchmarks/blob/4048020faf4bb3f6b7345b0b0183ec545ac80660/scientific/tlt-time-003/README.md) | `e279a16ac6f2262b9c6fd877903e1b56d7794299` |

### oscillator_reference.py

```python
#!/usr/bin/env python3
"""Deterministic harmonic-oscillator reference for TLT-TIME-003.

Uses velocity-Verlet integration, analytic comparison, and a time-step
convergence sweep. Standard library only. No TLT-specific dynamics.
"""
from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Config:
    mass: float = 1.0
    omega: float = 1.0
    x0: float = 1.0
    p0: float = 0.0
    dt: float = 0.01
    steps: int = 10000


def energy(x: float, p: float, cfg: Config) -> float:
    return p * p / (2.0 * cfg.mass) + 0.5 * cfg.mass * cfg.omega**2 * x * x


def acceleration(x: float, cfg: Config) -> float:
    return -(cfg.omega**2) * x


def verlet_step(x: float, p: float, cfg: Config) -> tuple[float, float]:
    half_p = p + 0.5 * cfg.mass * acceleration(x, cfg) * cfg.dt
    next_x = x + (half_p / cfg.mass) * cfg.dt
    next_p = half_p + 0.5 * cfg.mass * acceleration(next_x, cfg) * cfg.dt
    return next_x, next_p


def integrate(x: float, p: float, cfg: Config, steps: int) -> tuple[float, float]:
    for _ in range(steps):
        x, p = verlet_step(x, p, cfg)
    return x, p


def analytic(t: float, cfg: Config) -> tuple[float, float]:
    amplitude = math.sqrt(cfg.x0**2 + (cfg.p0 / (cfg.mass * cfg.omega)) ** 2)
    phase = math.atan2(-cfg.p0 / (cfg.mass * cfg.omega), cfg.x0)
    angle = cfg.omega * t + phase
    return (
        amplitude * math.cos(angle),
        -cfg.mass * cfg.omega * amplitude * math.sin(angle),
    )


def evaluate(cfg: Config) -> dict:
    if cfg.mass <= 0 or cfg.omega <= 0 or cfg.dt <= 0 or cfg.steps <= 0:
        raise ValueError("mass, omega, dt, and steps must be positive")

    e0 = energy(cfg.x0, cfg.p0, cfg)
    x, p = integrate(cfg.x0, cfg.p0, cfg, cfg.steps)
    final_time = cfg.dt * cfg.steps
    xa, pa = analytic(final_time, cfg)
    ef = energy(x, p, cfg)

    # Reverse momentum at the endpoint and evolve for the same duration.
    xr, pr = integrate(x, -p, cfg, cfg.steps)
    return {
        "config": asdict(cfg),
        "elapsed_time": final_time,
        "initial_energy": e0,
        "final_energy": ef,
        "relative_energy_error": abs(ef - e0) / max(abs(e0), 1e-300),
        "analytic_final_state": {"x": xa, "p": pa},
        "numerical_final_state": {"x": x, "p": p},
        "final_state_absolute_error": {"x": abs(x - xa), "p": abs(p - pa)},
        "time_reversal_return_error": {
            "x_vs_initial_x": abs(xr - cfg.x0),
            "p_vs_negative_initial_p": abs(pr + cfg.p0),
        },
    }


def run() -> dict:
    baseline = evaluate(Config())
    total_time = 100.0
    convergence = []
    for dt in (0.04, 0.02, 0.01, 0.005):
        steps = round(total_time / dt)
        convergence.append(evaluate(Config(dt=dt, steps=steps)))

    # Observed order from position error ratios for successive dt halvings.
    orders = []
    for coarse, fine in zip(convergence, convergence[1:]):
        ec = coarse["final_state_absolute_error"]["x"]
        ef = fine["final_state_absolute_error"]["x"]
        orders.append(math.log(ec / ef, 2.0) if ec > 0 and ef > 0 else None)

    return {
        "benchmark": "TLT-TIME-003A",
        "model": "one-dimensional harmonic oscillator",
        "status": "LOCAL_REFERENCE_EXECUTION",
        "method": "velocity-Verlet",
        "baseline": baseline,
        "convergence_sweep": convergence,
        "observed_position_error_order_per_halving": orders,
        "interpretation": (
            "Classical reference calculation only; not evidence for TLT. "
            "Numerical tolerances must be preregistered for formal acceptance."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
```

### committed_A.json

```json
{
  "baseline": {
    "analytic_final_state": {
      "p": 0.5063656411097588,
      "x": 0.8623188722876839
    },
    "config": {
      "dt": 0.01,
      "mass": 1.0,
      "omega": 1.0,
      "p0": 0.0,
      "steps": 10000,
      "x0": 1.0
    },
    "elapsed_time": 100.0,
    "final_energy": 0.4999967994703811,
    "final_state_absolute_error": {
      "p": 0.00036567263644793346,
      "x": 0.00021091319555999188
    },
    "initial_energy": 0.5,
    "numerical_final_state": {
      "p": 0.5059999684733109,
      "x": 0.8625297854832439
    },
    "relative_energy_error": 6.401059237770568e-06,
    "time_reversal_return_error": {
      "p_vs_negative_initial_p": 9.194034422677078e-17,
      "x_vs_initial_x": 2.220446049250313e-16
    }
  },
  "benchmark": "TLT-TIME-003A",
  "convergence_sweep": [
    {
      "analytic_final_state": {
        "p": 0.5063656411097588,
        "x": 0.8623188722876839
      },
      "config": {
        "dt": 0.04,
        "mass": 1.0,
        "omega": 1.0,
        "p0": 0.0,
        "steps": 2500,
        "x0": 1.0
      },
      "elapsed_time": 100.0,
      "final_energy": 0.49994987900696347,
      "final_state_absolute_error": {
        "p": 0.005861172418826666,
        "x": 0.0033571842336540536
      },
      "initial_energy": 0.5,
      "numerical_final_state": {
        "p": 0.5005044686909321,
        "x": 0.8656760565213379
      },
      "relative_energy_error": 0.00010024198607305745,
      "time_reversal_return_error": {
        "p_vs_negative_initial_p": 4.40619762898109e-16,
        "x_vs_initial_x": 1.5543122344752192e-15
      }
    },
    {
      "analytic_final_state": {
        "p": 0.5063656411097588,
        "x": 0.8623188722876839
      },
      "config": {
        "dt": 0.02,
        "mass": 1.0,
        "omega": 1.0,
        "p0": 0.0,
        "steps": 5000,
        "x0": 1.0
      },
      "elapsed_time": 100.0,
      "final_energy": 0.49998725240211955,
      "final_state_absolute_error": {
        "p": 0.00146321249651149,
        "x": 0.0008427825514799592
      },
      "initial_energy": 0.5,
      "numerical_final_state": {
        "p": 0.5049024286132473,
        "x": 0.8631616548391638
      },
      "relative_energy_error": 2.5495195760893985e-05,
      "time_reversal_return_error": {
        "p_vs_negative_initial_p": 1.7399276464047375e-15,
        "x_vs_initial_x": 1.2212453270876722e-15
      }
    },
    {
      "analytic_final_state": {
        "p": 0.5063656411097588,
        "x": 0.8623188722876839
      },
      "config": {
        "dt": 0.01,
        "mass": 1.0,
        "omega": 1.0,
        "p0": 0.0,
        "steps": 10000,
        "x0": 1.0
      },
      "elapsed_time": 100.0,
      "final_energy": 0.4999967994703811,
      "final_state_absolute_error": {
        "p": 0.00036567263644793346,
        "x": 0.00021091319555999188
      },
      "initial_energy": 0.5,
      "numerical_final_state": {
        "p": 0.5059999684733109,
        "x": 0.8625297854832439
      },
      "relative_energy_error": 6.401059237770568e-06,
      "time_reversal_return_error": {
        "p_vs_negative_initial_p": 9.194034422677078e-17,
        "x_vs_initial_x": 2.220446049250313e-16
      }
    },
    {
      "analytic_final_state": {
        "p": 0.5063656411097588,
        "x": 0.8623188722876839
      },
      "config": {
        "dt": 0.005,
        "mass": 1.0,
        "omega": 1.0,
        "p0": 0.0,
        "steps": 20000,
        "x0": 1.0
      },
      "elapsed_time": 100.0,
      "final_energy": 0.4999991990150009,
      "final_state_absolute_error": {
        "p": 9.140999661327864e-05,
        "x": 5.274189079496061e-05
      },
      "initial_energy": 0.5,
      "numerical_final_state": {
        "p": 0.5062742311131455,
        "x": 0.8623716141784789
      },
      "relative_energy_error": 1.6019699982106061e-06,
      "time_reversal_return_error": {
        "p_vs_negative_initial_p": 8.083811398051921e-16,
        "x_vs_initial_x": 3.552713678800501e-15
      }
    }
  ],
  "interpretation": "Classical reference calculation only; not evidence for TLT. Numerical tolerances must be preregistered for formal acceptance.",
  "method": "velocity-Verlet",
  "model": "one-dimensional harmonic oscillator",
  "observed_position_error_order_per_halving": [
    1.9940193598197895,
    1.9985110870387688,
    1.999628160828136
  ],
  "status": "LOCAL_REFERENCE_EXECUTION"
}
```

### mixing_reference.py

```python
#!/usr/bin/env python3
"""TLT-TIME-003B: reversible free streaming with declared spatial coarse-graining.

Standard-library-only reference model. This is a pedagogical Hamiltonian
reference, not a TLT-specific prediction and not a model of an interacting gas.
"""
from __future__ import annotations

import json
import math
import random
from typing import Iterable

SEED = 20261216
PARTICLES = 50_000
SPATIAL_BINS = 32
OBSERVATION_STEPS = (0, 1, 2, 4, 8, 16, 32)
REVERSAL_STEPS = 32


def periodic_distance(a: float, b: float) -> float:
    """Shortest distance on a unit-periodic coordinate."""
    return abs((a - b + 0.5) % 1.0 - 0.5)


def spatial_entropy(values: Iterable[float], bins: int, count: int) -> tuple[float, int]:
    """Shannon entropy of the declared binned spatial marginal, in nats."""
    histogram = [0] * bins
    for value in values:
        index = min(bins - 1, int((value % 1.0) * bins))
        histogram[index] += 1
    occupied = sum(number > 0 for number in histogram)
    entropy = 0.0
    for number in histogram:
        if number:
            probability = number / count
            entropy -= probability * math.log(probability)
    return entropy, occupied


def evolve(x: list[float], velocity: list[float], steps: int) -> list[float]:
    """Exact free-streaming update on a unit ring: x <- (x + v) mod 1."""
    return [(position + steps * speed) % 1.0
            for position, speed in zip(x, velocity)]


def run() -> dict:
    rng = random.Random(SEED)
    # Initially all particles occupy the left quarter; velocities are uniform
    # over [-1/2, 1/2). The ensemble is a reproducible Monte Carlo sample.
    x_initial = [0.25 * rng.random() for _ in range(PARTICLES)]
    velocity = [rng.random() - 0.5 for _ in range(PARTICLES)]

    observations = []
    for step in OBSERVATION_STEPS:
        positions = evolve(x_initial, velocity, step)
        entropy, occupied = spatial_entropy(positions, SPATIAL_BINS, PARTICLES)
        observations.append({
            "steps": step,
            "spatial_coarse_entropy_nats": entropy,
            "occupied_spatial_bins": occupied,
        })

    # Loschmidt-style reversal: reverse every velocity and evolve for the
    # same duration. The recovered state is (x_initial, -velocity).
    forward_positions = evolve(x_initial, velocity, REVERSAL_STEPS)
    reversed_velocity = [-speed for speed in velocity]
    recovered_positions = evolve(forward_positions, reversed_velocity, REVERSAL_STEPS)
    max_position_return_error = max(
        periodic_distance(a, b) for a, b in zip(recovered_positions, x_initial)
    )
    max_velocity_reversal_error = max(
        abs(a - b) for a, b in zip(reversed_velocity, [-v for v in velocity])
    )

    # Equal-weight particle identities are preserved by the bijective update.
    # ln(N) is the discrete label-ensemble entropy, NOT continuum Gibbs entropy.
    return {
        "benchmark_id": "TLT-TIME-003B",
        "status": "REFERENCE_EXECUTION_PENDING",
        "model": "one-dimensional free streaming on a unit-periodic ring",
        "seed": SEED,
        "particle_count": PARTICLES,
        "initial_position_support": [0.0, 0.25],
        "velocity_support": [-0.5, 0.5],
        "spatial_coarse_graining": {
            "bins": SPATIAL_BINS,
            "partition": "equal-width bins on [0, 1)",
            "entropy_definition": "H = -sum_i p_i ln(p_i), in nats",
        },
        "observations": observations,
        "reversal": {
            "steps_forward": REVERSAL_STEPS,
            "steps_after_velocity_reversal": REVERSAL_STEPS,
            "max_periodic_position_return_error": max_position_return_error,
            "max_velocity_reversal_error": max_velocity_reversal_error,
        },
        "information_accounting": {
            "equal_weight_particle_label_entropy_nats": math.log(PARTICLES),
            "interpretation": "Particle identities and exact sampled microstate are retained by the bijective map; this discrete bookkeeping quantity is not continuum Gibbs entropy.",
            "continuum_statement": "The corresponding incompressible Hamiltonian flow preserves fine-grained phase-space density and fine-grained Gibbs entropy under Liouville evolution.",
        },
        "interpretation_limits": [
            "Spatial marginal entropy is resolution-dependent and is not the full phase-space entropy.",
            "The rise is an outcome for this declared initial ensemble, seed, partition, and observation window; it is not a universal monotonicity theorem.",
            "The model is non-interacting free streaming, not an interacting gas or a derivation of TLT.",
            "A coarse observer loses access to correlations; the underlying reversible dynamics do not destroy them.",
            "No PASS/FAIL threshold has been preregistered; formal acceptance remains INCONCLUSIVE.",
        ],
        "acceptance": "INCONCLUSIVE",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
```

### committed_B.json

```json
{
  "acceptance": "INCONCLUSIVE",
  "benchmark_id": "TLT-TIME-003B",
  "information_accounting": {
    "continuum_statement": "The corresponding incompressible Hamiltonian flow preserves fine-grained phase-space density and fine-grained Gibbs entropy under Liouville evolution.",
    "equal_weight_particle_label_entropy_nats": 10.819778284410283,
    "interpretation": "Particle identities and exact sampled microstate are retained by the bijective map; this discrete bookkeeping quantity is not continuum Gibbs entropy."
  },
  "initial_position_support": [
    0.0,
    0.25
  ],
  "interpretation_limits": [
    "Spatial marginal entropy is resolution-dependent and is not the full phase-space entropy.",
    "The rise is an outcome for this declared initial ensemble, seed, partition, and observation window; it is not a universal monotonicity theorem.",
    "The model is non-interacting free streaming, not an interacting gas or a derivation of TLT.",
    "A coarse observer loses access to correlations; the underlying reversible dynamics do not destroy them.",
    "No PASS/FAIL threshold has been preregistered; formal acceptance remains INCONCLUSIVE."
  ],
  "model": "one-dimensional free streaming on a unit-periodic ring",
  "observations": [
    {
      "occupied_spatial_bins": 8,
      "spatial_coarse_entropy_nats": 2.07942372435472,
      "steps": 0
    },
    {
      "occupied_spatial_bins": 32,
      "spatial_coarse_entropy_nats": 3.4653477920696294,
      "steps": 1
    },
    {
      "occupied_spatial_bins": 32,
      "spatial_coarse_entropy_nats": 3.465564840202708,
      "steps": 2
    },
    {
      "occupied_spatial_bins": 32,
      "spatial_coarse_entropy_nats": 3.4653211762855194,
      "steps": 4
    },
    {
      "occupied_spatial_bins": 32,
      "spatial_coarse_entropy_nats": 3.465464420172145,
      "steps": 8
    },
    {
      "occupied_spatial_bins": 32,
      "spatial_coarse_entropy_nats": 3.465397206743579,
      "steps": 16
    },
    {
      "occupied_spatial_bins": 32,
      "spatial_coarse_entropy_nats": 3.4653393227573934,
      "steps": 32
    }
  ],
  "particle_count": 50000,
  "reversal": {
    "max_periodic_position_return_error": 2.6645352591003757e-15,
    "max_velocity_reversal_error": 0.0,
    "steps_after_velocity_reversal": 32,
    "steps_forward": 32
  },
  "seed": 20261216,
  "spatial_coarse_graining": {
    "bins": 32,
    "entropy_definition": "H = -sum_i p_i ln(p_i), in nats",
    "partition": "equal-width bins on [0, 1)"
  },
  "status": "REFERENCE_EXECUTION_PENDING",
  "velocity_support": [
    -0.5,
    0.5
  ]
}
```

## Appendix C · Auditing calculations

The script below uses the two supplied JSONs, the script outputs and the independent files. It also imports the two independent programs with their printing suppressed to compare the same numeric states.

### compare.py

```python
import contextlib, io, json, math, random, sys
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0, str(Path("snapshot/scientific/tlt-time-003").resolve()))
import oscillator_reference as osc
import mixing_reference as mix
with contextlib.redirect_stdout(io.StringIO()):
    from frozen import independent_A as ia, independent_B as ib

def read(prefix, tag):
    return json.loads(Path(f"{prefix}_{tag}.json").read_text(), parse_float=D)

def records(tag):
    return read("recorded", tag), read("committed", tag)

def shape(ref, out):
    print("only recorded", sorted(ref.keys()-out.keys()))
    print("only committed", sorted(out.keys()-ref.keys()))
    print("shared unequal", sorted(k for k in ref.keys() & out.keys() if ref[k] != out[k]))

a,c = records("A")
print("A")
shape(a,c)
assert c["baseline"] == c["convergence_sweep"][2]
print("dt exact_decimal_fields/7 frozen_metrics/5 n_at_Hmax t_at_Hmax max/end coordinate_differences")
et = []
xe = []
frozen = Path("frozen/A.txt").read_text().splitlines()[3:]
for i,(r,s,row) in enumerate(zip(a["convergence_sweep"], c["convergence_sweep"], frozen, strict=True)):
    cfg = s["config"]
    for k,v in a["config_family"].items():
        assert v == (s["elapsed_time"] if k=="total_time" else cfg[k])
    e,rev = s["final_state_absolute_error"],s["time_reversal_return_error"]
    rec = [r[k] for k in ("dt","steps","relative_energy_error","x_abs_error","p_abs_error","reversal_x_error","reversal_p_error")]
    out = [cfg["dt"],cfg["steps"],s["relative_energy_error"],e["x"],e["p"],rev["x_vs_initial_x"],rev["p_vs_negative_initial_p"]]
    left,orders,right = row.split("|")
    f = [D(v) for v in left.split()+right.split()]
    assert rec == out == f[:2]+f[5:10]
    et.append(float(rec[2]))
    xe.append(float(rec[3]))
    h,n = float(r["dt"]), r["steps"]
    cc = osc.Config(dt=h, steps=n)
    u = v = (1., 0.)
    err = []
    diffs = 0
    for j in range(n+1):
        if j:
            u,v = ia.advance(*u,h), osc.verlet_step(*v,cc)
        diffs += sum(p!=q for p,q in zip(u,v))
        err.append(abs(osc.energy(*v,cc)-.5)/.5)
    assert max(err)==float(f[2])
    j = err.index(max(err))
    print(h,"7/7 5/5",j, j*h, max(err)/float(rec[2]),diffs)
print("Hend coarse/fine", [u/v for u,v in zip(et,et[1:])])
print("Xend coarse/fine", [u/v for u,v in zip(xe,xe[1:])])
key = "observed_position_error_order_per_halving"
print("recorded committed delta_decimal(committed-recorded) nearest_0.001 log2 log_base_2_given_recorded_x")
for i,(r,s) in enumerate(zip(a[key],c[key],strict=True)):
    ratio = xe[i]/xe[i+1]
    print(r,s,s-r,round(s,3),math.log2(ratio),math.log(ratio,2))
    assert float(s)==math.log(ratio,2)

b,d = records("B")
print("B")
shape(b,d)
print("step occupied recorded committed delta_decimal delta_binary64 ULPs ln_K-minus-recorded")
for r,s in zip(b["observations"],d["observations"],strict=True):
    t = r["steps"]
    y = ib.stream(ib.x, ib.v, t)
    k,val = ib.observe(y)
    assert t == s["steps"] and k == r["occupied_spatial_bins"] == s["occupied_spatial_bins"]
    assert y == mix.evolve(ib.x, ib.v, t)
    h = "spatial_coarse_entropy_nats"
    assert r[h] == D(str(val))
    counts = [0]*32
    for z in y:
        counts[int(32*z)%32] += 1
    prob = [n/ib.N for n in counts if n]
    terms = [-q*math.log(q) for q in prob]
    seq = 0.
    for term in terms:
        seq += term
    assert seq == float(s[h]) == mix.spatial_entropy(y,32,ib.N)[0]
    assert math.fsum(terms) == val
    delta = seq-val
    print(t,k,r[h],s[h],s[h]-r[h],delta,delta/math.ulp(val),math.log(k)-val)
print("identical reported reversal fields", b["reversal"] == d["reversal"])
print("identical information accounting", b["information_accounting"] == d["information_accounting"])
print("only differing interpretation_limits 1-based", [i for i,(u,v) in enumerate(zip(b["interpretation_limits"],d["interpretation_limits"],strict=True),1) if u!=v])
p = list(zip(ib.z,ib.x))
assert ib.z==mix.evolve(mix.evolve(ib.x,ib.v,32),ib.rv,32)
u = max(abs(math.remainder(x-y,1.)) for x,y in p)
v = max(mix.periodic_distance(x,y) for x,y in p)
print("return direct_remainder shifted_modulo binary64_difference count_x_unequal",u,v,v-u,sum(x!=y for x,y in p))
print("ln(4) ln(8) ln(32) ln(50000)",*(math.log(k) for k in (4,8,32,50000)))
print("expected leading entropy deficits at 8,32 bins",*( (k-1)/(2*ib.N) for k in (8,32)))
print("python",sys.implementation.name,sys.version_info[:3],"epsilon",sys.float_info.epsilon)
```

### checks.txt

```text
A
only recorded ['assessment', 'config_family', 'execution_note']
only committed ['baseline']
shared unequal ['convergence_sweep', 'interpretation', 'observed_position_error_order_per_halving']
dt exact_decimal_fields/7 frozen_metrics/5 n_at_Hmax t_at_Hmax max/end coordinate_differences
0.04 7/7 5/5 589 23.56 3.990343365428824 0
0.02 7/7 5/5 1021 20.42 3.9223075957290865 0
0.01 7/7 5/5 9896 98.96000000000001 3.90560336907375 0
0.005 7/7 5/5 19792 98.96000000000001 3.9014463350926243 0
Hend coarse/fine [3.9317990343425584, 3.982965133404036, 3.9957422704048917]
Xend coarse/fine [3.983452466782454, 3.9958739861785424, 3.998969175753256]
recorded committed delta_decimal(committed-recorded) nearest_0.001 log2 log_base_2_given_recorded_x
1.994 1.9940193598197895 0.0000193598197895 1.994 1.9940193598197893 1.9940193598197895
2.003 1.9985110870387688 -0.0044889129612312 1.999 1.9985110870387688 1.9985110870387688
1.999 1.999628160828136 0.000628160828136 2.000 1.999628160828136 1.999628160828136
B
only recorded ['execution_note']
only committed []
shared unequal ['interpretation_limits', 'observations', 'status']
step occupied recorded committed delta_decimal delta_binary64 ULPs ln_K-minus-recorded
0 8 2.07942372435472 2.07942372435472 0E-14 0.0 0.0 1.7817325115743188e-05
1 32 3.46534779206963 3.4653477920696294 -6E-16 -4.440892098500626e-16 -1.0 0.0003881107300967024
2 32 3.465564840202708 3.465564840202708 0E-15 0.0 0.0 0.00017106259701860083
4 32 3.4653211762855194 3.4653211762855194 0E-16 0.0 0.0 0.00041472651420715323
8 32 3.4654644201721454 3.465464420172145 -4E-16 -4.440892098500626e-16 -1.0 0.0002714826275811433
16 32 3.46539720674358 3.465397206743579 -1E-15 -8.881784197001252e-16 -2.0 0.0003386960561466701
32 32 3.4653393227573934 3.4653393227573934 0E-16 0.0 0.0 0.0003965800423331167
identical reported reversal fields True
identical information accounting True
only differing interpretation_limits 1-based [5]
return direct_remainder shifted_modulo binary64_difference count_x_unequal 2.6367796834847468e-15 2.6645352591003757e-15 2.7755575615628914e-17 47694
ln(4) ln(8) ln(32) ln(50000) 1.3862943611198906 2.0794415416798357 3.4657359027997265 10.819778284410283
expected leading entropy deficits at 8,32 bins 7e-05 0.00031
python cpython (3, 12, 16) epsilon 2.220446049250313e-16
```

### diagnostics.py

```python
import io, contextlib, sys, json, math
from pathlib import Path
from decimal import Decimal as D
sys.path.insert(0, str(Path("snapshot/scientific/tlt-time-003").resolve()))
import mixing_reference as mix
with contextlib.redirect_stdout(io.StringIO()):
    from frozen import independent_B as ib

def tokens(name):
    return json.loads(Path(name+".json").read_text(),parse_float=str,parse_int=str)

print("A equivalent but differently written sweep numbers")
rows = zip(tokens("recorded_A")["convergence_sweep"],tokens("committed_A")["convergence_sweep"],strict=True)
for a,c in rows:
    for key,val in [("dt",c["config"]["dt"]),("steps",c["config"]["steps"]),
                    ("relative_energy_error",c["relative_energy_error"]),
                    ("x_abs_error",c["final_state_absolute_error"]["x"]),
                    ("p_abs_error",c["final_state_absolute_error"]["p"]),
                    ("reversal_x_error",c["time_reversal_return_error"]["x_vs_initial_x"]),
                    ("reversal_p_error",c["time_reversal_return_error"]["p_vs_negative_initial_p"])]:
        if a[key]!=val and D(a[key])==D(val):
            print(a["dt"],key,a[key],val)
print("B example of finite-precision collision on the initial position grid")
for i,(a,b) in enumerate(zip(ib.x,ib.v)):
    other = a+2.**-55
    if other<.25 and a!=other:
        y,z = mix.evolve([a,other],[b,b],32)
        if y==z:
            print("index x x_alternate v y y_alternate",i,a,other,b,y,z)
            break
print("B paired differences from ln(32) if dx*dp=1/32 with p=v")
for t in (0,1,2,4,8,16,32):
    y = ib.stream(ib.x,ib.v,t)
    print(t,ib.observe(y)[1]-math.log(32))
```

### diagnostics.txt

```text
A equivalent but differently written sweep numbers
0.02 relative_energy_error 0.000025495195760893985 2.5495195760893985e-05
0.01 relative_energy_error 0.000006401059237770568 6.401059237770568e-06
0.005 relative_energy_error 0.0000016019699982106061 1.6019699982106061e-06
0.005 x_abs_error 0.00005274189079496061 5.274189079496061e-05
0.005 p_abs_error 0.00009140999661327864 9.140999661327864e-05
B example of finite-precision collision on the initial position grid
index x x_alternate v y y_alternate 0 0.019050587787093315 0.019050587787093343 0.16141086509134517 0.18419827071013906 0.18419827071013906
B paired differences from ln(32) if dx*dp=1/32 with p=v
0 -1.3863121784450065
1 -0.0003881107300967024
2 -0.00017106259701860083
4 -0.00041472651420715323
8 -0.0002714826275811433
16 -0.0003386960561466701
32 -0.0003965800423331167
```

## Appendix D · Run commands, environment and replay

The following are the computational commands, grouped by stage with file-creation, display and navigation steps omitted. Paths are relative to the evidence directory. The checksum list is a digest of local inputs and outputs. It carries no third-party signature or timestamp.


```bash
(cd frozen && python3 independent_A.py > A.txt && sha256sum independent_A.py A.txt > A.sha256 && chmod a-w independent_A.py A.txt A.sha256)
(cd frozen && python3 independent_B.py > B.txt && sha256sum independent_B.py B.txt > B.sha256 && chmod a-w independent_B.py B.txt B.sha256)
# The two programs and outputs were saved and hashed before GitHub retrieval.
# After obtaining the snapshot and the transcribed embedded files:
(cd snapshot && while read -r sha path; do test "$(git hash-object "$path")" = "$sha" || exit 1; done < ../blobs.txt)
cmp recorded_A.json snapshot/results/TLT-TIME-003A-local-reference-2026-12-16.json
cmp recorded_B.json snapshot/results/TLT-TIME-003B-local-reference-2026-12-16.json
python3 snapshot/scientific/tlt-time-003/oscillator_reference.py > committed_A.json
python3 snapshot/scientific/tlt-time-003/mixing_reference.py > committed_B.json
sha256sum committed_A.json committed_B.json
diff -u --label independent_A.py --label oscillator_reference.py frozen/independent_A.py snapshot/scientific/tlt-time-003/oscillator_reference.py > oscillator.diff || test "$?" -eq 1
diff -u --label independent_B.py --label mixing_reference.py frozen/independent_B.py snapshot/scientific/tlt-time-003/mixing_reference.py > mixing.diff || test "$?" -eq 1
wc -l oscillator.diff mixing.diff
python3 -B compare.py > checks.txt
(cd frozen && sha256sum -c A.sha256 -c B.sha256)
python3 -B diagnostics.py > diagnostics.txt
python3 -B -c 'import sys, platform, decimal; print(sys.executable,platform.python_implementation(),platform.python_version(),platform.machine());print("decimal",decimal.__version__, "libmpdec",decimal.__libmpdec_version__)'
git --version
sha256sum --version | head -n 1
diff --version | head -n 1
bash --version | head -n 1
python3 -B replay.py
```

### Script output digests, line counts, freeze verification and environment

```text
9ec2bcbac0a1a03df5ee6715d51ad7936715331149a628a39cb382585dfe02ed  committed_A.json
14d01ad093bf42a6a9f7ff43ad8e97ff0f8d4f7c09b149c5dfa72ee4d5c611da  committed_B.json
  152 oscillator.diff
  143 mixing.diff
  295 total
independent_A.py: OK
A.txt: OK
independent_B.py: OK
B.txt: OK
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python3 CPython 3.12.16 x86_64
decimal 1.70 libmpdec 4.0.0
git version 2.56.1
sha256sum (GNU coreutils) 9.7
diff (GNU diffutils) 3.10
GNU bash, version 5.2.37(1)-release (x86_64-pc-linux-gnu)
```

### replay.py

Run `python3 -B replay.py` from the extracted directory. This needs no network or package installation. The program validates the evidence digests and bundled source blobs, reruns the six programs in a temporary directory and reports any differences. It skips two runtime lines when comparing the oscillator table. All other output checks are strict. A different math library or Python release can change last digits. A replay difference is a prompt to inspect the output, not a formal benchmark failure.

```python
"""Run this from the extracted evidence directory with Python 3.12.16."""
import hashlib, shutil, subprocess, sys, tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
for line in (root / "SHA256SUMS").read_text().splitlines():
    expected, name = line.split("  ",1)
    if hashlib.sha256((root/name).read_bytes()).hexdigest() != expected:
        raise ValueError("Archive content changed: "+name)
print("Archive SHA-256 checks passed")
for line in (root/"blobs.txt").read_text().splitlines():
    expected,name = line.split("  ",1)
    path = root/"snapshot"/name
    if not path.exists():
        continue  # documentation URLs only
    buf = path.read_bytes()
    git = hashlib.sha1(b"blob "+str(len(buf)).encode()+b"\0"+buf).hexdigest()
    if git != expected:
        raise ValueError("Source blob changed: "+name)
    print("Verified Git blob",name)
scripts = "snapshot/scientific/tlt-time-003/"
runs = [("frozen/independent_A.py","frozen/A.txt"),
        ("frozen/independent_B.py","frozen/B.txt"),
        (scripts+"oscillator_reference.py","committed_A.json"),
        (scripts+"mixing_reference.py","committed_B.json"),
        ("compare.py","checks.txt"),("diagnostics.py","diagnostics.txt")]
differences = 0
with tempfile.TemporaryDirectory() as dest:
    tmp = Path(dest)
    for name in ["recorded_A.json","recorded_B.json"]+[s for s,_ in runs]:
        (tmp/name).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(root/name,tmp/name)
    for script,out in runs:
        p = subprocess.run([sys.executable,"-B",script],cwd=tmp,capture_output=True)
        (tmp/out).write_bytes(p.stdout)
        if p.returncode:
            print("Failed",script,p.stderr.decode())
            differences += 1
            continue
        captured = p.stdout
        expected = (root/out).read_bytes()
        if out=="frozen/A.txt":
            print("Current runtime",captured.splitlines()[0].decode())
            # Compare the full numeric table even if the runtime header changes.
            captured,expected = (v.splitlines()[2:] for v in (captured,expected))
        if captured != expected:
            print("Differs",out)
            print(p.stdout.decode())
            differences += 1
        else:
            print("Matches",out)
print("Different or failed outputs",differences)
sys.exit(bool(differences))
```

### First full-workspace replay

```text
Archive SHA-256 checks passed
Verified Git blob scientific/tlt-time-003/oscillator_reference.py
Verified Git blob scientific/tlt-time-003/mixing_reference.py
Verified Git blob GOVERNANCE.md
Verified Git blob README.md
Verified Git blob protocols/TLT-TIME-003.md
Verified Git blob results/TLT-TIME-003A-local-reference-2026-12-16.json
Verified Git blob results/TLT-TIME-003B-local-reference-2026-12-16.json
Verified Git blob scientific/tlt-time-003/README.md
Current runtime 3.12.16 (main, Dec  8 2026, 22:30:23) [Clang 23.1.3 ]
Matches frozen/A.txt
Matches frozen/B.txt
Matches committed_A.json
Matches committed_B.json
Matches checks.txt
Matches diagnostics.txt
Different or failed outputs 0
```

The compact archive includes the two executed source files and the two supplied result records. It omits the other repository files. The Git blob list retains their IDs for reference. The replay will only print Git verification lines for files present under `snapshot/`.

### Evidence checksums

```text
467dff117c72428088e18d1a0a3f1b611ad683929299bce23aee74334e640b56  blobs.txt
8ebe7ff824f28c0add94b08f243966bc251c38452cfa0ceadb2256031b4dbd45  frozen/A.sha256
af229e7d979cd1f5f1aae194e098195cf1155fee5026968bfa18ca51e01674a9  frozen/A.txt
7007cbbcbf030f312b61d0557f66892ab86b0ea5343c83cdd9aa44d351a3be54  frozen/B.sha256
c861a88992455be9e2020e44e618f7df1e6f44a8e896bb0e1a8862a0841c6223  frozen/B.txt
a2b6f35150bb4fc7593fb0c2ad836fe937071a4bbe5101457d8ae3940e528ddc  frozen/independent_A.py
6860aaec21a11cab2a4a1be9c2f6f7251ee1613c08ac267b1e1c467c8227f607  frozen/independent_B.py
3d183ef2d5f6c55fc18532bb22555b64a9e22b5b4cb74767d173e112c2006e18  recorded_A.json
d003897fc60d6d1ec324a2a3d585d4edd8fa1cc51a864b06fe7147dfea186dbc  recorded_B.json
9ec2bcbac0a1a03df5ee6715d51ad7936715331149a628a39cb382585dfe02ed  committed_A.json
14d01ad093bf42a6a9f7ff43ad8e97ff0f8d4f7c09b149c5dfa72ee4d5c611da  committed_B.json
f22f6a77dad42b5ffeb6174b93267aff742cd446ce2b93638e8dfe532a4e944b  snapshot/scientific/tlt-time-003/mixing_reference.py
08049a0b71fdb592053c2d921b2aef2f0ec18dce973bfd3a44f8b59919e28a4e  snapshot/scientific/tlt-time-003/oscillator_reference.py
dcb90176ac86c501ce3cc70e0e78549bf976bc01ae4ea78c56637d4ba7f19f59  compare.py
4e646222419f36f671ab0083400b4d923ad080aeeb402ccba07104bd2191c258  diagnostics.py
a677619866df48b273e68dba6e9cbbd66b8169e70b7629fdaa2b4cc1b9b8865a  mixing.diff
58796a13834b011798ab533316fbfb9a38ef4ceb63429521c30e2c8350c37853  oscillator.diff
f41e9c4a5268413990319a51c6fbbf82306c42addda7de475ade8b0a19b08453  checks.txt
502d7f8a6d54e59473ba161605a91f5421d9c68df7ba81d018905fb1549d2d13  diagnostics.txt
4373667743144686bce2713b523ca1477389a87a428548a667f344968bd1576e  replay.py
```
