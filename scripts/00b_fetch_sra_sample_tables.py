import io
import time
import urllib.parse
import urllib.request
import pandas as pd

PROJECTS = {
    "iPSC_GSE349169": "PRJNA1537506",
    "MotorNeuron_GSE121569": "PRJNA497804",
}

def fetch_sra_runinfo(bioproject: str) -> pd.DataFrame:
    # 1. Search SRA UIDs for the BioProject
    esearch_url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
        f"?db=sra&term={urllib.parse.quote(bioproject + '[BioProject]')}&retmax=200&retmode=json"
    )
    with urllib.request.urlopen(esearch_url) as resp:
        data = resp.read().decode("utf-8")
    import json
    uids = json.loads(data)["esearchresult"]["idlist"]
    if not uids:
        raise ValueError(f"No SRA records found for {bioproject}")

    # 2. Fetch full RunInfo CSV table in one batch
    efetch_url = (
        "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
        f"?db=sra&id={','.join(uids)}&rettype=runinfo&retmode=text"
    )
    with urllib.request.urlopen(efetch_url) as resp:
        csv_text = resp.read().decode("utf-8")

    df = pd.read_csv(io.StringIO(csv_text))
    # Drop any blank header lines if NCBI inserts empty rows
    df = df[df["Run"].notna() & (df["Run"] != "Run")].copy()
    return df

all_tables = []
for label, prj in PROJECTS.items():
    print(f"\n==================== {label} ({prj}) ====================")
    df = fetch_sra_runinfo(prj)
    df["Dataset_Arm"] = label
    all_tables.append(df)

    cols = [c for c in ["Run", "BioSample", "SampleName", "LibraryLayout", "AvgSpotLen", "size_MB"] if c in df.columns]
    print(df[cols].to_string(index=False))
    print(f"Total runs: {len(df)} | Unique BioSamples: {df['BioSample'].nunique()} | Total Size (GB): {df['size_MB'].sum() / 1024:.2f}")
    time.sleep(0.5)  # Respect NCBI 3 req/sec rate limit

combined = pd.concat(all_tables, ignore_index=True)
combined.to_csv("metadata/sra_runinfo_raw.csv", index=False)
print("\nSaved full SRA RunInfo table to metadata/sra_runinfo_raw.csv")
