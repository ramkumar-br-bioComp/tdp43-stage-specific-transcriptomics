import urllib.request
import json
import pandas as pd

# Search GEO DataSets (gds) for human TDP-43 knockdown across differentiation/cell states
query = (
    '("TDP-43"[All Fields] OR "TARDBP"[All Fields]) AND '
    '("knockdown"[All Fields] OR "depletion"[All Fields] OR "siRNA"[All Fields] OR "shRNA"[All Fields] OR "CRISPR"[All Fields]) AND '
    '("iPSC"[All Fields] OR "pluripotent"[All Fields] OR "progenitor"[All Fields] OR "differentiation"[All Fields] OR "neuron"[All Fields]) AND '
    '"Homo sapiens"[Organism] AND "Expression profiling by high throughput sequencing"[DataSet Type]'
)

esearch_url = (
    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    f"?db=gds&term={urllib.parse.quote(query)}&retmax=100&retmode=json"
)
with urllib.request.urlopen(esearch_url) as resp:
    ids = json.loads(resp.read().decode())["esearchresult"]["idlist"]

print(f"Total matching GEO records found: {len(ids)}")

# Fetch summaries in one batch
esummary_url = (
    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
    f"?db=gds&id={','.join(ids)}&retmode=json"
)
with urllib.request.urlopen(esummary_url) as resp:
    summaries = json.loads(resp.read().decode())["result"]

rows = []
for uid in ids:
    rec = summaries.get(uid, {})
    rows.append({
        "GSE": rec.get("accession", ""),
        "Samples": rec.get("n_samples", 0),
        "Title": rec.get("title", ""),
        "Summary": rec.get("summary", "")[:220] + "..."
    })

df = pd.DataFrame(rows)
df.to_csv("metadata/geo_candidate_triage.csv", index=False)
print(df[["GSE", "Samples", "Title"]].to_string(index=False))
