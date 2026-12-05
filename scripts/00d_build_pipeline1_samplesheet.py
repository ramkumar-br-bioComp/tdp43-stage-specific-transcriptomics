import pandas as pd

df = pd.read_csv("metadata/sra_decoded_samples.csv")

# 1. Filter GSE349169: keep only Scramble siRNA and TARDBP siRNA
gse349 = df[
    (df["Dataset_Arm"] == "iPSC_GSE349169") &
    (df["GSM_Title"].str.contains("Scramble siRNA|TARDBP siRNA", case=False, na=False))
].copy()
gse349["Cohort"] = "GSE349169_iPSC_MN"
gse349["Condition"] = gse349["GSM_Title"].apply(
    lambda x: "TDP43_KD" if "TARDBP siRNA" in x else "Control"
)
gse349["Donor_or_Batch"] = gse349["GSM_Title"].str.extract(r"(CTRL\d+)")[0]

# 2. Filter GSE121569: keep only scramble siRNA and TDP43 siRNA
gse121 = df[
    (df["Dataset_Arm"] == "MotorNeuron_GSE121569") &
    (df["GSM_Title"].str.contains("scramble siRNA|TDP43 siRNA", case=False, na=False))
].copy()
gse121["Cohort"] = "GSE121569_hESC_MN"
gse121["Condition"] = gse121["GSM_Title"].apply(
    lambda x: "TDP43_KD" if "TDP43 siRNA" in x else "Control"
)
gse121["Donor_or_Batch"] = "HUES64_hESC"

filtered = pd.concat([gse349, gse121], ignore_index=True)

# Collapse multi-lane runs into 1 row per biological replicate (BioSample / GSM)
samplesheet = (
    filtered.groupby(["Cohort", "SampleName", "BioSample", "Condition", "Donor_or_Batch"], as_index=False)
    .agg(
        Num_Lanes=("Run", "count"),
        SRR_Runs=("Run", lambda x: ";".join(sorted(x))),
        Total_MB=("size_MB", "sum")
    )
    .sort_values(["Cohort", "Condition", "Donor_or_Batch", "SampleName"])
)

samplesheet["Sample_ID"] = (
    samplesheet["Cohort"].str.split("_").str[0] + "_" +
    samplesheet["Condition"] + "_" +
    samplesheet["Donor_or_Batch"] + "_" +
    samplesheet["SampleName"]
)

cols = ["Sample_ID", "Cohort", "Condition", "Donor_or_Batch", "SampleName", "BioSample", "Num_Lanes", "SRR_Runs", "Total_MB"]
samplesheet = samplesheet[cols]
samplesheet.to_csv("metadata/pipeline1_samplesheet.csv", index=False)

print(samplesheet[["Sample_ID", "Condition", "Donor_or_Batch", "Num_Lanes", "Total_MB"]].to_string(index=False))
print(f"\nTotal BioSamples: {len(samplesheet)} | Total SRA Runs: {samplesheet['Num_Lanes'].sum()} | Total Raw Size: {samplesheet['Total_MB'].sum()/1024:.2f} GB")
