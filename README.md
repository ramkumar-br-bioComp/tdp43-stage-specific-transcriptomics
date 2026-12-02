
#Stage-specific transcriptomics of TDP-43 (*TARDBP*)

##Biological Hypothesis
TDP-43 is an ubiquitously found DNA/RNA binding protein involved in various RNA metabolism events and reported to be aggregating in cytoplasm and affecting homeostasis in ALS/FTD patients
This repository is to investigate independently and as a learning process to know TDP-43 dependent transcripts and protein co-factors shift across pluripotent, progenitor, and differentiated human cell states. 

## Live Project Roadmap & Progress
| Phase | Milestone | Status | Key Artifact |
| :--- | :--- | :--- | :--- |
| **01** | Experimental Design & Automated GEO Metadata Triage | **In Progress** | `scripts/00_geo_triage.py`, `metadata/geo_candidate_triage.csv` |
| **02** | Quality Control (`fastp` / `MultiQC`) & Quantification (`Salmon`) | Pending | `scripts/01_qc_quant.sh`, `results/multiqc/` |
| **03** | Factorial Differential Expression (`~ stage + kd + stage:kd`) | Pending | `scripts/02_pydeseq2_interaction.py` |
| **04** | Cryptic Exon Inspection & Pathway / Interactome Integration | Pending | `scripts/03_splicing_and_interactome.py` |


## Engineering & Decision Log
All experimental decisions, dataset audit verdicts, errors, and troubleshooting steps are documented chronologically in [`docs/LAB_LOG.md`](docs/LAB_LOG.md).

