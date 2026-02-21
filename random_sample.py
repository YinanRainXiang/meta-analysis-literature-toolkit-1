import pandas as pd

# ============================================================
# Randomly sample 200 records from a Zotero-exported CSV
#
# Usage:
#   Place your Zotero CSV file in the same folder and run this script.
#
# Output:
#   Kappa_Sample_200.xlsx
# ============================================================

INPUT_FILE  = "zotero_export.csv"
OUTPUT_FILE = "Kappa_Sample_200.xlsx"
SAMPLE_SIZE = 200
RANDOM_SEED = 2025  # Change to get a different sample

df = pd.read_csv(INPUT_FILE, encoding='utf-8')

sample = df.sample(n=min(SAMPLE_SIZE, len(df)), random_state=RANDOM_SEED)

sample.to_excel(OUTPUT_FILE, index=False)
print(f"Done: {len(sample)} records saved to {OUTPUT_FILE}")
