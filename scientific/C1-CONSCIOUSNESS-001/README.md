# C1-CONSCIOUSNESS-001 — Multidimensional, Evidence-Based Consciousness Research

**Version:** 0.1  
**Status:** RESEARCH SPECIFICATION — PROPOSED; NOT PREREGISTERED, NOT RUN, NOT VALIDATED  
**Owner:** Civilisation.One  
**Repository:** `Civilisation-one/Benchmarks`  
**Date:** 2026-12-29

## 1. Purpose

C1-CONSCIOUSNESS-001 defines a falsifiable research programme for studying relationships among conscious-state indicators, cognitive performance, metacognition, neural dynamics, agency, and temporal continuity.

The programme does **not** claim to solve the hard problem of consciousness, directly measure subjective experience, establish sentience from behaviour, or rank the worth of people or systems.

Its central research question is:

> Can changes in observable and reportable indicators associated with conscious states, cognitive capacity, and agency be measured reproducibly without treating those indicators as direct proof of subjective experience?

## 2. Epistemic boundaries

Every result must be assigned to one of three categories:

1. **Observable:** direct instrument readings, task performance, behavioural records, and first-person reports as reports.
2. **Inferential:** conclusions supported by a stated model, assumptions, validation data, and uncertainty.
3. **Unknown:** claims not identified by the available observations, including the presence or character of subjective experience where it cannot be independently established.

A first-person report is evidence that a report was made; it is not an instrument-independent reading of phenomenology. Behavioural unresponsiveness is not, by itself, proof that consciousness is absent. Neural complexity is not equivalent to subjective experience.

## 3. Three independent profiles

The programme reports three profiles separately. It must not collapse them into a single consciousness, intelligence, moral-worth, or human-value score.

### Profile A — Conscious-state indicators (C1-CS)

Candidate observations:
- Structured first-person reports, where communication is possible.
- Attention and perceptual-task performance.
- Sleep, wakefulness, and anaesthetic state labels established independently of the index under evaluation.
- Emotional-state and wellbeing reports, kept distinct from neural measures.

### Profile B — Cognitive capacity and neural dynamics (C1-CC)

Candidate observations:
- Preregistered reasoning and problem-solving tasks.
- Memory and learning performance.
- Metacognitive confidence–accuracy calibration.
- Neural complexity measures, including perturbational and spontaneous EEG indices.

### Profile C — Agency and temporal integration (C1-AG)

Candidate observations:
- Goal-directed choice under controlled conditions.
- Self-regulation and response to feedback.
- Causal intervention tasks with explicit action/outcome definitions.
- Longitudinal stability and change in memory, self-model, and behaviour.

These are research dimensions, not fixed properties of a person's identity. Results are context-, task-, and state-dependent.

## 4. Neural-complexity module C1-NI-04

### 4.1 Primary candidate: original Perturbational Complexity Index (PCI)

The original PCI operationalises the complexity of cortical responses to a controlled perturbation. In the established human TMS/hd-EEG implementation:

1. Deliver a documented transcranial magnetic stimulation (TMS) pulse at a specified cortical target.
2. Record the evoked response using high-density EEG.
3. Apply documented preprocessing, artifact rejection, source reconstruction, and response-window selection.
4. Quantify the spatiotemporal response using the published PCI algorithm, including Lempel–Ziv complexity.
5. Preserve raw and processed data, parameter settings, exclusions, code version, and per-trial/per-condition outputs.

PCI is an empirical index of the brain's capacity to generate differentiated, distributed responses to perturbation. It is not a direct measurement of subjective experience and does not uniquely identify the underlying causal architecture.

The often-cited empirical cutoff near **0.31** belongs to a particular original-PCI calibration and validation context. It is not a universal biological constant, a general threshold for every population, or a cutoff that may be transferred to PCIst or other estimators. Any threshold used in a new study must be justified and preregistered for that estimator and target population.

### 4.2 Secondary candidate: PCIst

PCIst is a state-transition-based perturbational complexity estimator intended to reduce computational cost. It is a distinct estimator with its own preprocessing, dimensionality-reduction, component-selection, and thresholding choices.

Requirements:
- Implement the published algorithm and record the exact implementation/version.
- Do not apply the original PCI numerical cutoff to PCIst.
- Calibrate and validate PCIst independently against a declared benchmark population.
- Report estimator-specific units/range and threshold derivation.
- Include sham/no-pulse controls and signal-quality controls.
- Where feasible, use held-out trials or fully out-of-sample fitting for data-dependent basis, component, and threshold selection.
- Report sensitivity to stimulation site, intensity, EEG montage, preprocessing, SNR, and excluded trials.

### 4.3 Spontaneous EEG complexity

Spontaneous EEG measures, including Lempel–Ziv complexity and permutation-based variants, may be evaluated as secondary, observational measures.

They do not actively perturb the system and therefore do not provide the same intervention-based evidence as TMS-evoked PCI. Analyses must assess sensitivity to spectral composition, autocorrelation, filtering, reference choice, signal length, artifact rejection, and sampling rate.

### 4.4 Integrated-information and other theoretical measures

Neural complexity and integrated-information-inspired measures may be included as exploratory analyses only when the estimator is mathematically specified, computationally tractable, and reproducible. No theoretical measure receives a clinical or consciousness threshold merely by definition.

## 5. Experimental protocol

Every human study must be reviewed and approved under applicable research ethics, safety, consent, and clinical governance requirements. This repository is a research specification, not a clinical instruction to administer TMS or diagnose an individual.

A study preregistration must define:

- Research question, target population, inclusion/exclusion criteria, and recruitment plan.
- Primary and secondary outcomes, estimator version, acquisition hardware, montage, stimulation target and parameters.
- Preprocessing pipeline, artifact rules, response windows, and missing-data handling.
- Comparator conditions and independent reference labels.
- Sample-size justification and stopping rule.
- Primary statistical model, multiplicity handling, confidence-interval method, and sensitivity analyses.
- Data/code availability, privacy protections, consent limits, and independent analysis plan.
- Deviations and protocol amendments, each timestamped and versioned.

### Required controls

- Sham/no-pulse or otherwise appropriate negative control.
- Positive/reference conditions appropriate to the study question.
- Signal-quality and artifact controls.
- Independent reference labels where feasible; avoid circularly defining the target label using the index being evaluated.
- Held-out validation data not used for threshold selection or tuning.
- Independent replication before broad generalisation.

## 6. Null hypotheses and falsification

At minimum, preregister the following nulls:

- **H0-1 (no state discrimination):** the index does not discriminate the preregistered conscious-state reference conditions better than the declared baseline.
- **H0-2 (no perturbation specificity):** observed complexity is not reliably greater or more informative in genuine perturbation trials than in matched sham/no-pulse controls.
- **H0-3 (no out-of-sample generalisation):** performance does not replicate in held-out participants/sites or an independent cohort.
- **H0-4 (no incremental value):** the perturbational index adds no prespecified predictive or stratification value beyond the declared clinical/behavioural and spontaneous-EEG baselines.
- **H0-5 (pipeline dependence):** the result is not robust to preregistered reasonable variations in preprocessing, stimulation site, SNR, or trial selection.

Failure to reject a null is not proof of equivalence. Equivalence or non-inferiority requires a separately justified margin and test.

## 7. Statistical and reporting requirements

Report, as applicable:
- Sample size, participant-level denominators, missingness, exclusions, and reasons.
- Per-participant distributions, not only group averages.
- Sensitivity, specificity, predictive values, ROC/AUC, and calibration only where the reference labels and study design support them.
- Confidence intervals and uncertainty intervals; effect sizes and exact statistical procedures.
- Site, state, medication/anaesthetic context, injury characteristics, and relevant covariates.
- Between-session, within-session, and inter-site reliability where measured.
- All preregistered analyses, deviations, negative results, and exploratory analyses clearly labelled.

Do not describe a high index as proof of awareness, a low index as proof of absence of experience, or any result as a ranking of persons.

## 8. Data provenance and reproducibility

Each run record must preserve:
- Protocol ID and immutable version/hash.
- Dataset identifier, source, licence/consent basis, and participant-level de-identification method.
- Acquisition hardware/software and calibration details.
- Raw-data checksums and data-access restrictions.
- Preprocessing code commit, environment, dependencies, parameters, random seeds, and logs.
- Estimator implementation and version, parameter file, and output checksums.
- Exclusion ledger, deviations, analyst roles, and independent review.
- Exact command or workflow used to reproduce each reported result.

No result is accepted as **PASS** without accessible artefacts sufficient for independent verification, subject to lawful privacy restrictions.

## 9. Result states

- **PASS:** all preregistered primary criteria met on the specified validation data and artefacts independently reproduced.
- **FAIL:** one or more preregistered failure criteria met.
- **INCONCLUSIVE:** insufficient data, uncertainty too wide, protocol deviation, or evidence that supports neither pass nor fail.

Until a preregistration is locked and a run is independently reproduced, the status remains **PROPOSED / NOT RUN / NOT VALIDATED**.

## 10. Limitations and prohibited inferences

1. PCI and PCIst are brain-response complexity measures, not direct phenomenological meters.
2. Their validated domain is specific; extension to other populations, recording modalities, animals, organoids, or artificial systems requires new validation.
3. Neural complexity does not establish intelligence, moral status, personhood, or human worth.
4. A single scalar index cannot fully describe the multidimensional dynamics of a brain.
5. Thresholds depend on estimator, acquisition, population, and reference conditions.
6. Clinical utility requires prospective, independent validation and appropriate professional governance.
7. No result from this programme alone establishes a metaphysical theory of consciousness.

## 11. Initial evidence base

The following foundational and relevant studies inform the protocol. Their inclusion does not imply that every claim in this specification has been independently replicated or that the methods are universally clinically validated.

1. Casali, A. G., et al. (2013). *A theoretically based index of consciousness independent of sensory processing and behavior*. Science Translational Medicine. Original PCI proposal and validation across wakefulness, sleep, anaesthesia, and brain-injured participants.
2. Casarotto, S., et al. (2016). *Stratification of unresponsive patients by an independently validated index of brain complexity*. Annals of Neurology. Independent benchmark validation and application to disorders of consciousness.
3. Comolatti, R., et al. (2019). *A fast and general method to empirically estimate the complexity of brain responses to transcranial and intracranial stimulations*. PCIst methodology.
4. Sinitsyn, D. O., et al. (2020). *Detecting the potential for consciousness in unresponsive patients using the perturbational complexity index*. Brain Sciences. Independent patient cohort.
5. Casarotto, S., et al. (2024). *Dissociations between spontaneous electroencephalographic features and the perturbational complexity index in the minimally conscious state*. European Journal of Neuroscience. Comparison of spontaneous EEG features and PCI in MCS.

A 2026 methodological critique has raised a potential selection-bias issue for PCIst in high-dimensional, low-SNR regimes. Treat this as a methodological warning requiring independent assessment, not as settled evidence that invalidates the clinical PCIst literature. Future non-clinical extensions should use sham controls and out-of-sample estimation.

## 12. Development status and next gates

| Gate | Deliverable | Status |
|---|---|---|
| G0 | Research specification | Draft v0.1 |
| G1 | Evidence/reference audit and exact algorithm provenance | Pending |
| G2 | Frozen preregistration and null model | Not started |
| G3 | Data access, ethics, and acquisition plan | Not started |
| G4 | Reproducible implementation and unit tests | Not started |
| G5 | Pilot with sham and held-out controls | Not run |
| G6 | Independent replication | Not run |
| G7 | Evidence review and publication decision | Not started |

**Current claim:** C1-CONSCIOUSNESS-001 is a proposed research framework. No experiment has been conducted by this repository update, no clinical validation is claimed, and no consciousness or sentience score is assigned to any person or system.
