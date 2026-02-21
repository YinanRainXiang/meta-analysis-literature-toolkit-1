import pandas as pd
import os

# ============================================================
# Compare records from two Excel files by Article Title
# Use “Article Title” as the unique key to perform set operations: identify the intersection between the two files and extract records unique to Query.xlsx, saving them as QueryUnique.xlsx.
# Usage:
#   Place Query.xlsx and Merge.xlsx in the same folder and run this script.
#
# Output:
#   Match1and2.xlsx — records found in both databases
#   QueryUnique.xlsx    — records only in Query
# ============================================================

def process_excel_files(file1_path, file2_path):
    print("Processing files...")

    # Check if files exist
    if not os.path.exists(file1_path) or not os.path.exists(file2_path):
        print(f"Error: Cannot find {file1_path} or {file2_path}. Make sure query.xlsx and Merge.xlsx are in the same folder.")
        return

    # Read Excel files
    try:
        df1 = pd.read_excel(file1_path)
        df2 = pd.read_excel(file2_path)
        print("Files loaded successfully.")
    except Exception as e:
        print(f"Error reading files: {e}")
        return

    # Check for required column
    for df, path in [(df1, file1_path), (df2, file2_path)]:
        if 'Article Title' not in df.columns:
            print(f"Error: 'Article Title' column not found in {path}")
            return

    # Task A: Records found in both files (output full rows from Merge)
    matched_df = df2[df2['Article Title'].isin(df1['Article Title'])]
    matched_df.to_excel('Match1and2.xlsx', index=False)
    print(f"\nMatched records saved to: Match1and2.xlsx ({len(matched_df)} rows)")

    # Task B: Records only in Query
    unique_df = df1[~df1['Article Title'].isin(df2['Article Title'])]
    unique_df.to_excel('QueryUnique.xlsx', index=False)
    print(f"Query-only records saved to: QueryUnique.xlsx ({len(unique_df)} rows)")

if __name__ == "__main__":
    process_excel_files('Query.xlsx', 'Merge.xlsx')