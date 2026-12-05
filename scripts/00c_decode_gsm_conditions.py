import json
import time
import urllib.parse
import urllib.request
import pandas as pd

df = pd.read_csv("metadata/sra_runinfo_raw.csv")
unique_gsms = df["SampleName"].dropna().unique().tolist()
print(f"Decoding {len(unique_gsms)} unique GSM sample titles from NCBI GEO...")

# Query GEO DataSets (db=gds) for all GSM accessions in batches
gsm_records = []
batch_size = 20
for i in range(0, len(unique_gsms), batch_size):
    batch = unique_gsms[i:i + batch_size]
    term = " OR ".join([f"{g}[Accession]" for g in batch])
    esearch_url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
        f"?db=gds&term={urllib.parse.quote(term)}&retmax=100&retmode=json"
    )
    with urllib.request.urlopen(esearch_url) as resp:
        uids = json.loads(resp.read().decode())["esearchresult"]["idlist"]

    if uids:
        esummary_url = (
            "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
            f"?db=gds&id={','.join(uids)}&retmode=json"
        )
        with urllib.request.urlopen(esummary_url) as resp:
            res = json.loads(resp.read().decode())["result"]
        for uid in uids:
            item = res.get(uid, {})
            if item.get("accession", "").startswith("GSM"):
                gsm_records.append({
                    "SampleName": item.get("accession"),
                    "GSM_Title": item.get("title", ""),
                    "Source_Name": item.get("summary", "")[:140]
                })
    time.sleep(0.5)

gsm_df = pd.DataFrame(gsm_records).drop_duplicates(subset=["SampleName"])
merged = df.merge(gsm_df, on="SampleName", how="left")
merged.to_csv("metadata/sra_decoded_samples.csv", index=False)

# Print compact BioSample-level summary (1 row per biological replicate)
summary = (
    merged.groupby(["Dataset_Arm", "SampleName", "BioSample", "GSM_Title"], dropna=False)
    .agg(
        Num_Runs=("Run", "count"),
        SRR_List=("Run", lambda x: ",".join(x)),
        Total_MB=("size_MB", "sum")
    )
    .reset_index()
)
print(summary.to_string(index=False))
