# C1-DNA-DUPLEX-001 — Independent Verification of Double-Stranded Codon Information

**Version:** 0.1  
**Status:** PROPOSED — NOT RUN — NOT VALIDATED  
**Track:** Scientific / computational biology

## 1. Scope and claim discipline

This benchmark independently evaluates claims associated with the proposed Double-Stranded Codon Torus and related sequential-DNA hypotheses. It does not assume those claims are correct.

Separate three evidence levels:

1. **Mathematical validity:** identities and operator properties follow from stated definitions.
2. **Statistical evidence:** sequence-level effects survive appropriate controls and independent datasets.
3. **Biological mechanism:** a molecular mechanism is supported by direct experimental evidence.

A result at one level does not establish the next. In particular, computational ORF existence does not establish translation, and sequence correlation does not establish a biological programming mechanism.

## 2. Research questions

- RQ1: Are the proposed codon-torus and reverse-complement operators correctly defined and implemented?
- RQ2: Does a duplex-aware model explain held-out synonymous codon-choice patterns beyond amino-acid, codon, dinucleotide, trinucleotide, GC-content, GC3, gene, and phylogenetic baselines?
- RQ3: Are reported window-length effects, including the proposed 30-codon scale, reproducible across independent datasets and robust to alternative window definitions?
- RQ4: Do reported topology and genetic-code classifications remain stable under independently specified graph constructions and perturbations?
- RQ5: Do claims about synthetic mRNA alternative reading frames correspond to experimentally supported translation, rather than ORF existence alone?

## 3. Dataset and provenance

Use versioned, licensed public datasets with immutable accession lists and checksums. Candidate sources include NCBI RefSeq, GenBank, and published T2T assemblies.

Record assembly accession/version, organism, annotation release, gene/transcript identifiers, genetic-code table, extraction and strand rules, inclusion/exclusion criteria, source-file checksums, download date, source URL, and licence.

Do not silently mix assemblies, annotation releases, transcript sets, or genetic-code tables. Human analyses must distinguish T2T-CHM13 and the separately sourced HG002 Y chromosome in the CHM13v2.0 combined assembly.

Begin with a pilot dataset and a preregistered independent holdout. Expansion to a 100-genome reproduction is a separate milestone. Reconstruct the original denominators independently where possible.

## 4. Mathematical verification

### DV-01 — Codon state space

Exhaustively enumerate the 64 triplets over a four-symbol alphabet. Verify bijections between nucleotide symbols, residues in Z/4Z, triplet indices, and codon labels. Publish the exact encoding convention.

### DV-02 — Reverse-complement map

Implement reverse complementation directly from the declared base mapping. Exhaustively compare the implementation against:

rho(c) = -R c + 3·1 (mod 4)

State the matrix R, vector convention, and nucleotide-to-residue encoding. Verify involution, bijection, fixed points, and isometry only under an explicitly defined metric. Do not assume the formula is correct independently of its encoding convention.

### DV-03 — Eigenspace decomposition

Construct the 64-by-64 permutation matrix for rho. Verify its spectrum, rank, eigenspace dimensions, and decomposition using exact integer/rational arithmetic where possible. Floating-point tolerances are secondary checks, not proofs.

### DV-04 — Duplex channel counting

Independently derive the orbit structure of the reverse-complement action on the 64 codons. Reconcile any claimed 56-channel representation with the explicit orbit table. Define channel and synonymous dimension before reporting counts.

### DV-05 — Transition-space decomposition

Reconstruct the proposed 4096-dimensional transition space and Klein-four-group action. Publish group generators, representation matrices, projector definitions, ranks, and proof that projectors are orthogonal under the stated inner product. Independently verify the claimed dimensions 1056 + 1024 + 1024 + 992 = 4096.

No claim that GC3 effects vanish identically is accepted without a proof of the exact statistic, its domain, and assumptions under which cancellation holds.

## 5. Statistical verification

Compare at minimum three preregistered models:

- **M0 — Composition baseline:** amino-acid sequence, codon frequencies, GC/GC3, and declared gene-level covariates.
- **M1 — Local-context baseline:** M0 plus codon-pair, dinucleotide, trinucleotide, and local sequence-context features.
- **M2 — Duplex-aware candidate:** M1 plus explicitly defined reverse-complement/antisense features proposed by the authors.

Use identical data partitions, targets, preprocessing, permitted information, and evaluation metrics. Prevent leakage across homologous genes, transcripts, strains, and closely related species. Report within-species and cross-species generalisation where applicable.

Primary predictive metric: held-out log-likelihood or another preregistered proper scoring rule. Secondary metrics may include calibration, accuracy, and information gain. Report uncertainty intervals, sample sizes, denominators, missingness, and effect sizes.

The duplex model must outperform M1 on untouched holdout data to establish incremental predictive value. Statistical significance alone is insufficient; report practical effect size and robustness.

## 6. Confounder and null-model controls

At minimum evaluate amino-acid preservation, codon-frequency preservation, GC and GC3 composition, dinucleotide and trinucleotide composition, gene length and expression where available, exon/intron and splice-junction annotation, strand and reading-frame definitions, gene-family and phylogenetic dependence, annotation quality and assembly gaps, matched synonymous recoding controls, and block-preserving/composition-preserving nulls.

Analytical null expectations are welcome, but deterministic computation does not remove model misspecification or sampling uncertainty. Report the assumptions of every null model and the exact quantity it tests.

## 7. Window-length and topology tests

### DV-06 — Window-length effects

Test the proposed 30-codon scale against a preregistered range of window lengths. Correct for multiple comparisons and avoid selecting the strongest window on the final holdout set. Distinguish a statistical length scale from a proposed ribosomal mechanism.

### DV-07 — Topological claims

Specify graph or simplicial-complex construction, vertices, edges, weights, filtration, coefficient field, and boundary conditions before computing Betti numbers. Reproduce the claimed b1 change only from the published construction. Test sensitivity to alternative valid encodings and perturbations. A Betti-number change is a property of the constructed object, not by itself evidence of a biological phase transition.

## 8. Synthetic mRNA and translation claims

### DV-08 — ORF versus translation

For any reported alternative-frame ORF, independently verify sequence orientation, frame, start/stop definition, transcript sequence, and genetic code. ORF presence alone is not evidence of translation.

Claims about BNT162b2 or mRNA-1273 require exact, versioned reference sequences and reproducible frame calculations. Distinguish the reverse complement of an mRNA from an RNA molecule actually present in the sample. Claims of translated products require direct experimental evidence such as ribosome profiling, validated peptide detection, or an appropriately controlled translation assay.

The Mulroney et al. 2024 work on modified-mRNA-associated +1 ribosomal frameshifting must be represented accurately and must not be treated as proof of every vaccine-specific or antisense-ORF claim.

## 9. Execution and reporting

Every run must preserve source-code commit and release, dataset accessions/versions/checksums, environment and dependencies, complete configuration and preprocessing parameters, random seeds where stochastic procedures are used, raw outputs and per-case evidence, metric definitions and denominators, uncertainty and sensitivity analyses, failures/exclusions, and deviations from protocol.

Use Civilisation.One statuses:

- **PASS:** all preregistered acceptance criteria met.
- **FAIL:** one or more decisive criteria not met.
- **INCONCLUSIVE:** evidence is insufficient, underpowered, unavailable, or materially ambiguous.

A mathematically exact result may still be statistically or biologically inconclusive.

## 10. Acceptance criteria

Move from PROPOSED to SPECIFIED only after the encoding, data manifest, model definitions, partitions, metrics, and thresholds are frozen.

Move to EXECUTED only when code and data are available and a complete run record is preserved.

No theorem, biological mechanism, or cross-genome generalisation claim is accepted solely from the authors' reported summary. Independent implementation and independent review are required.

## 11. Initial deliverables

1. Exact codon and reverse-complement enumeration.
2. Algebraic verification script with exhaustive tests.
3. Dataset manifest and checksums.
4. Preregistered M0/M1/M2 comparison.
5. Confounder and null-model report.
6. Reproducible run record and machine-readable results.
7. Independent review recording disagreements and unresolved claims.

## 12. References

- Logvinovich and Perez, proposed Double-Stranded Codon Torus research trilogy and associated code: https://github.com/Dr-Logvinovich/codon-torus-syntax
- Telomere-to-Telomere Consortium, Science (2022): https://doi.org/10.1126/science.abj6987
- Mulroney et al., “N1-methylpseudouridylation of mRNA causes +1 ribosomal frameshifting,” Nature (2024): https://doi.org/10.1038/s41586-023-06800-3

**Current status: PROPOSED — NOT RUN — NOT VALIDATED.**


## 7.1 DV-06.1.1 — H4 correction gate

The source-reconstruction follow-up is tracked in the verification directory:

- H4 corrected estimand: `verification/DV-06.1.1-H4-CORRECTION-SPEC.md`
- Corrected implementation: `verification/dv06_h4_corrected.py`
- Source reconciliation: `verification/DV-06.1.1-SOURCE-RECONCILIATION.md`
- Execution record: `verification/DV-06.1.1-TEST-RESULTS.json`
- Report: `verification/DV-06.1.1-REPORT.md`

The corrected H4 comparison must use the same eligible sequence set E_L = {i : n_i >= 2L} and the same transition denominator for the real sequence and every shuffle replicate. Report pooled-by-transition scoring and gene-weighted sensitivity separately. Resample independent gene/sequence units, not overlapping windows. L=29 and L=30 must be reported jointly under a frozen tested-length family.

The H4 block permutation preserves within-block transitions and changes block-boundary adjacency. It is not, by itself, evidence of a biological interaction spanning exactly L codons.

**Current DV-06.1.1 status: SPECIFICATION AND IMPLEMENTATION COMMITTED; SYNTHETIC EXECUTION NOT RECORDED; BIOLOGICAL ANALYSIS NOT RUN.** The 30-codon claim remains NOT VALIDATED.
