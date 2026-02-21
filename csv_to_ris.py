import pandas as pd

# ============================================================
# Convert a CSV file to RIS format for import into Zotero
#
# Usage:
#   Place your CSV file in the same folder and run this script.
#
# Output:
#   Kappa_Sample_200.ris
# ============================================================

INPUT_FILE  = "Kappa_Sample_200.csv"
OUTPUT_FILE = "Kappa_Sample_200.ris"

df = pd.read_csv(INPUT_FILE, encoding='utf-8')

with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    for _, row in df.iterrows():
        f.write("TY  - JOUR\n")

        if pd.notna(row.get('Title')):
            f.write(f"TI  - {row['Title']}\n")

        if pd.notna(row.get('Author')):
            for author in str(row['Author']).split(';'):
                f.write(f"AU  - {author.strip()}\n")

        if pd.notna(row.get('Year')):
            f.write(f"PY  - {row['Year']}\n")

        if pd.notna(row.get('Journal')):
            f.write(f"JO  - {row['Journal']}\n")

        if pd.notna(row.get('Abstract')):
            f.write(f"AB  - {row['Abstract']}\n")

        if pd.notna(row.get('DOI')):
            f.write(f"DO  - {row['DOI']}\n")

        if pd.notna(row.get('URL')):
            f.write(f"UR  - {row['URL']}\n")

        f.write("ER  - \n\n")

print(f"Done: {OUTPUT_FILE}")