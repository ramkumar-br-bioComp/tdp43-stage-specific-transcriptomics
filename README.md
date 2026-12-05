# Stage-Specific & Cross-Protocol Transcriptomics of TDP-43 (*TARDBP*)

## Biological Hypothesis
TDP-43 (*TARDBP*) is a ubiquitously expressed nuclear RNA-binding protein whose pathological nuclear clearance and cytoplasmic aggregation characterize >97% of amyotrophic lateral sclerosis (ALS) and ~45% of frontotemporal lobar degeneration (FTLD) cases. Despite ubiquitous expression, TDP-43 loss triggers starkly cell-type- and stage-specific cryptic splicing and transcript dysregulation (e.g., *STMN2*, *UNC13A*). This repository implements a reproducible, multi-cohort bioinformatics framework to:
1. Identify **core, protocol- and donor-independent TDP-43 RNA substrates** across human stem-cell-derived motor neuron systems (**Pipeline 1**).
2. Contrast differentiated motor neuron targets against **cross-protocol motor neurons (`GSE261875`) and a mandatory pluripotent/progenitor baseline (`Cohort 3`)** to isolate neuronal-specific vs. ubiquitous TDP-43 regulation (**Pipeline 2**).
3. Integrate **physical RBP binding (ENCODE eCLIP), stage-specific protein interactors, pharmacological rescue (`GSE283507`), subcellular soma/neurite transport (`GSE299341`), and RBP specificity (`FUS`/`SFPQ` KD)** into a unified mechanistic synthesis (**Phase 4**).

---

## Sequential Architecture & Live Project Progress

### Pipeline 1: Core Human Motor Neuron TDP-43 Knockdown Discovery *(Active)*
* **Cohort 1 (`GSE349169` / `PRJNA1537506`):** Human iPSC-derived motor neurons across 4 independent donors (`CTRL1, CTRL3, CTRL4, CTRL5`), paired `Scramble siRNA` ($n=4$) vs. `TARDBP siRNA` ($n=4$), paired-end (32 multi-lane SRA runs collapsed to 8 BioSamples).
* **Cohort 2 (`GSE121569` / `PRJNA497804`):** Human hESC-derived motor neurons (`HUES64`), `scramble siRNA` ($n=6$) vs. `TDP43 siRNA` ($n=6$), paired-end (12 BioSamples).

| Phase | Milestone | Status | Key Deliverables |
| :--- | :--- | :--- | :--- |
| **01** | Automated GEO/SRA Triage & Metadata Decoding | **Complete** | `scripts/00_geo_triage.py`, `scripts/00b–00d_*.py`, `metadata/pipeline1_samplesheet.csv` |
| **02** | Read QC (`fastp` / `MultiQC`) & Pseudo-Alignment (`Salmon`) | **Next** | `scripts/01_qc_salmon_pipeline1.sh`, `results/multiqc/`, `results/salmon/*/quant.sf` |
| **03** | Within-Study Differential Expression (`PyDESeq2`) & Cryptic Splicing | Pending | `scripts/02_pydeseq2_pipeline1.py`, PCA, Volcano & Cross-Cohort $\log_2\text{FC}$ Quadrant Plots |

---

### Pipeline 2: Cross-Protocol Robustness & Mandatory Pluripotent/Progenitor Anchor *(Queued)*
Executed end-to-end after Pipeline 1 completion to separate neuron-restricted TDP-43 substrates from ubiquitous housekeeping targets:
* **Cohort 2A (`GSE261875` / `PRJNA1089256`):** Independent human iPSC-derived motor neuron TDP-43 perturbation system.
* **Cohort 3 (Mandatory Pluripotent / Progenitor Anchor):** Undifferentiated human pluripotent stem cell (`hESC`/`iPSC`) or neural progenitor (`NPC`) TDP-43 knockdown baseline (`Control` vs. `TDP43_KD`).

---

### Phase 4: Orthogonal Multi-Omics & Translational Validation *(Capstone Synthesis)*
* **Phase 4A (Direct Binding & Co-Factor Interactome):** ENCODE TDP-43 eCLIP peak overlap + BioGRID/STRING protein interactors across pluripotent vs. differentiated states.
* **Phase 4B (`GSE283507` / `PRJNA1194128`):** Gene-set enrichment & drug-reversibility test in CRISPR-corrected isogenic *TARDBP*-mutant motor neurons treated with Ropinirole.
* **Phase 4C (`GSE299341` / PMC12309387):** Subcellular spatial validation (`Soma` vs. `Neurite` compartment enrichment) in i3Neurons upon TDP-43 knockdown.
* **Phase 4D (`GSE349169` Orthogonal RBP Controls):** Specificity contrast comparing `TARDBP siRNA` against matched `FUS siRNA` and `SFPQ siRNA` across `CTRL1, 3, 4, 5`.

---

## Repository Structure
```text
tdp43-stage-specific-transcriptomics/
├── docs/
│   └── LAB_LOG.md                     # Chronological engineering log, dataset audits & troubleshooting
├── envs/                              # Reproducible Conda/Micromamba environment YAML specifications
├── metadata/
│   ├── geo_candidate_triage.csv       # Automated GEO DataSets triage (32 candidate studies)
│   ├── sra_runinfo_raw.csv            # Raw NCBI SRA RunInfo metadata
│   ├── sra_decoded_samples.csv        # GSM-decoded biological metadata (38 BioSamples)
│   └── pipeline1_samplesheet.csv      # Locked 20-BioSample design matrix for Pipeline 1
├── scripts/                           # Modular Python & Bash analysis scripts
├── results/                           # Publication-ready figures (300 DPI), MultiQC & DE tables
└── .gitignore                         # Excludes raw FASTQs, BAMs, and aligner indexes
