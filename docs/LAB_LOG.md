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
