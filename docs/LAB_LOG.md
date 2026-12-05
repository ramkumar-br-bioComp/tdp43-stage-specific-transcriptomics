# Engineering & Scientific Lab Log — TDP-43 Stage-Specific Transcriptomics

## Entry 001 — Project Design & Infrastructure Audit
- **Date:** 2026-12-01
- **Objective:** Establish biological hypothesis, statistical design, and local/cloud compute boundaries.
- **Hypothesis:** Ubiquitously expressed TDP-43 (*TARDBP*) regulates distinct RNA substrates and splicing targets across pluripotent, progenitor, and differentiated human cell states, driven by stage-specific protein interactors.
- **Key Decisions & Precautions:**
  - **Experimental Design:** $2 \times 2$ (or $2 \times 3$) factorial perturbation (`TDP43_KD vs. Control` within each purified cell stage) using an interaction term (`~ stage + treatment + stage:treatment`) rather than naive Venn-diagram overlaps.
  - **Dataset Inclusion Criteria:** *Homo sapiens*, paired-end sequencing, biological replicates $n \ge 3$ per group, $\ge 2$ isogenic differentiation stages within a single `GSE` series to prevent cross-study batch confounding.
  - **Hardware Guardrail (Local Ubuntu):** Intel i7-7700HQ (8 threads), 7.6 GiB RAM (4.6 GiB free), 12 GiB free on `/`. Heavy FASTQ download, `fastp`, and `Salmon` quantification must run on UseGalaxy.eu or AWS SageMaker (with streaming/cleanup), reserving local Ubuntu strictly for `PyDESeq2`, splicing checks, and multi-omics integration.
  - **Security & Git Hygiene:** Exclude `*.fastq.gz`, `*.bam`, `Salmon` indexes, and `logs/*.raw` via `.gitignore`; never commit `ghp_...` tokens.

---

## Entry 002 — GEO Dataset Search & Audit
- **Date:** 2026-12-01
- **Query Used:** `("TDP-43"[All Fields] OR "TARDBP"[All Fields]) AND ("iPSC"[All Fields] OR "pluripotent"[All Fields] OR "progenitor"[All Fields] OR "differentiation"[All Fields] OR "neuron"[All Fields]) AND "Homo sapiens"[Organism] AND "Expression profiling by high throughput sequencing"[DataSet Type]`
- **Candidate Accessions Audited:** *(To be filled after your GEO search)*

## Entry 003 — Special-Case Translational Validation Arm Defined (`GSE283507`)
- **Date:** 2026-12-05
- **Candidate Audited:** `GSE283507` (`PRJNA1194128`, 54 samples) — *Ropinirole improves the ALS phenotype of TDP43-mutant iPSC-derived motor neurons via a D2R-independent mechanism*.
- **Verdict:** **Deferred from Discovery; Locked as Phase 4B (Translational & Drug-Rescue Validation).**
- **Rationale & Countermeasures:**
  - *Strengths:* Isogenic CRISPR-corrected *TARDBP* mutant vs. WT motor neurons + small-molecule rescue (`+Ropinirole`).
  - *Limitations for Primary Discovery:* Profiles only a single differentiated stage (motor neurons) and tests chronic missense mutation + drug rescue rather than acute `TDP-43` knockdown.
  - *Execution Rule:* Test enrichment and Ropinirole reversibility strictly on the differentiated-neuron TDP-43 target gene set discovered in Phase 3 (using GEO supplementary count matrices where available to avoid 300+ GB FASTQ overhead).

---

## Entry 004 — Orthogonal Subcellular Localization Arm Defined (`GSE299341`)
- **Date:** 2026-12-05
- **Candidate Audited:** `GSE299341` (PMC12309387, 52 samples) — *Altered mRNA transport and local translation in i3Neurons with RNA binding protein knockdown*.
- **Verdict:** **Rejected from Discovery; Locked as Phase 4C (Soma vs. Neurite Subcellular Localization Check).**
- **Rationale & Countermeasures:**
  - *Limitations for Primary Discovery:* Profiles a single differentiated cell state (i3Neurons) partitioned spatially (`Soma` vs. `Neurite`) to study local translation rather than developmental stage transitions.
  - *Execution Rule:* Evaluate whether Phase 3 differentiated-neuron TDP-43 substrates show preferential neuritic depletion (`~ compartment + knockdown + compartment:knockdown`), never pooling soma and neurite counts blindly.

---

## Entry 005 — SRA/GSM Decoding, Sequential Two-Pipeline Lock & Local Storage Strategy
- **Date:** 2026-12-05
- **Action Taken:** Executed `scripts/00b_fetch_sra_sample_tables.py` and `scripts/00c_decode_gsm_conditions.py` across 38 unique `GSM` records (`GSE349169` + `GSE121569`), followed by `scripts/00d_build_pipeline1_samplesheet.py`.
- **Critical Findings & Statistical Safeguards:**
  1. **True Cell Identity of `GSE349169`:** Full `GSM_Title` decoding revealed all 20 BioSamples in `GSE349169` are **human iPSC-derived motor neurons** (not undifferentiated iPSCs), making `GSE349169` ($n=4$ paired donors: `CTRL1, 3, 4, 5`) + `GSE121569` ($n=6$ hESC-derived motor neuron replicates) an ideal cross-study motor neuron core (**Pipeline 1**, 20 BioSamples, ~69.4 GB raw FASTQs).
  2. **Technical Lane Collapse (`GSE349169`):** Each of the 8 selected `GSE349169` BioSamples spans 4 flow-cell lanes (32 `SRR` runs); lanes must be concatenated per `BioSample` prior to `Salmon` quantification so `PyDESeq2` models $n=4$ biological donors rather than $n=16$ pseudo-replicates.
  3. **Control Purity & Paired Donor Formula:** Excluded `Untreated`, `no siRNA`, and `fluorescent siRNA` controls so `TARDBP siRNA` is compared strictly against matched `Scramble siRNA`. In `GSE349169`, `PyDESeq2` will model `~ donor + condition` to account for inter-donor baseline variance; cross-study comparisons between `GSE349169` and `GSE121569` will compare within-study $\log_2\text{FC}$ vectors rather than pooling raw counts.
  4. **Sequential Execution & Mandatory Cohort 3 Anchor:**
     - **Pipeline 1 (Active):** Run `GSE349169` + `GSE121569` end-to-end (Phases 1–3) first.
     - **Pipeline 2 (Next):** Run `GSE261875` (cross-protocol motor neurons) + **Cohort 3 (Mandatory Pluripotent/Progenitor Anchor)** end-to-end to separate differentiated-neuron-specific substrates from ubiquitous/pluripotent TDP-43 targets.
     - **Phase 4 Synthesis:** Integrate ENCODE eCLIP + BioGRID/STRING interactors (**4A**), `GSE283507` drug rescue (**4B**), `GSE299341` soma/neurite localization (**4C**), and `GSE349169` `FUS`/`SFPQ` RBP-specificity controls (**4D**).
  5. **Hardware & Dual-Boot Storage Guardrail:** Local drive audit (`lsblk` / `df -hT`) confirmed 367 GB free on `/media/rambala/Gamma` (`ntfs`/`fuseblk`) and 10.6 GB free on `/` (`ext2`, 7.6 GiB RAM). Cold `.fastq.gz` archives are routed strictly to `/media/rambala/Gamma/tdp43_raw_archive` (never inside the Git repo), while `micromamba` environments and lightweight `Salmon` indexes remain on native Linux `/` (or UseGalaxy.eu) to prevent NTFS POSIX/symlink failures.

