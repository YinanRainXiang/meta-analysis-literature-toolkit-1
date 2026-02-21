import pandas as pd
import os
import re

# ============================================================
# Compare a query list against Merge.xlsx using fuzzy title matching
#
# Fuzzy matching ignores differences in case, punctuation, and whitespace.
# e.g. "Study: Case A" and "study case a" are treated as the same title.
#
# Usage:
#   Place Merge.xlsx and your query file in the same folder and run this script.
#   Query file can be:
#     - Query.xlsx  (Excel file with an "Article Title" column)
#     - query.txt   (plain text file with one title per line)
#
# Output:
#   Match.xlsx      — records found in both files
#   QueryUnique.xlsx — records in your query list not found in Merge.xlsx
#   NotFound.txt    — titles from query list that had no match (if input is txt)
# ============================================================


def normalize(text):
    """Remove case, punctuation, and whitespace for fuzzy comparison."""
    if pd.isna(text):
        return ""
    return re.sub(r'[^a-z0-9]', '', str(text).lower())


def load_query(query_path):
    """Load query titles from either an xlsx or txt file.
    Returns a DataFrame with columns: [original_title, fingerprint]
    """
    ext = os.path.splitext(query_path)[1].lower()

    if ext in ['.xlsx', '.xls']:
        df = pd.read_excel(query_path)
        if 'Article Title' not in df.columns:
            raise ValueError(f"'Article Title' column not found in {query_path}")
        titles = df['Article Title'].dropna().tolist()

    elif ext == '.txt':
        with open(query_path, 'r', encoding='utf-8') as f:
            titles = [line.strip() for line in f if line.strip()]

    else:
        raise ValueError(f"Unsupported file format: {ext}. Use .xlsx or .txt")

    return pd.DataFrame({
        'original_title': titles,
        'fingerprint': [normalize(t) for t in titles]
    })


def compare(query_path, merge_path):
    print(f"Query file : {query_path}")
    print(f"Target file: {merge_path}\n")

    # Check files exist
    for path in [query_path, merge_path]:
        if not os.path.exists(path):
            print(f"Error: Cannot find {path}")
            return

    # Load files
    try:
        query_df = load_query(query_path)
        merge_df = pd.read_excel(merge_path)
    except Exception as e:
        print(f"Error loading files: {e}")
        return

    if 'Article Title' not in merge_df.columns:
        print(f"Error: 'Article Title' column not found in {merge_path}")
        return

    # Generate fingerprints for Merge.xlsx
    merge_df['fingerprint'] = merge_df['Article Title'].apply(normalize)

    print(f"Query titles : {len(query_df)}")
    print(f"Merge records: {len(merge_df)}\n")

    # Match query titles against Merge.xlsx
    matched_rows = []
    not_found = []

    for _, row in query_df.iterrows():
        matches = merge_df[merge_df['fingerprint'] == row['fingerprint']]
        if not matches.empty:
            result = matches.copy()
            result.insert(0, 'Matched_Query', row['original_title'])
            matched_rows.append(result)
        else:
            not_found.append(row['original_title'])

    # Save Match.xlsx
    if matched_rows:
        match_df = pd.concat(matched_rows, ignore_index=True)
        match_df = match_df.drop(columns=['fingerprint'])
        match_df.to_excel('Match.xlsx', index=False)
        print(f"Matched: {len(match_df)} records saved to Match.xlsx")
    else:
        print("No matches found.")

    # Save QueryUnique.xlsx (titles in query but not in Merge)
    not_found_df = pd.DataFrame({'Article Title': not_found})
    not_found_df.to_excel('QueryUnique.xlsx', index=False)
    print(f"Not found: {len(not_found)} titles saved to QueryUnique.xlsx")

    # If input was txt, also save NotFound.txt
    if query_path.endswith('.txt') and not_found:
        with open('NotFound.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(not_found))
        print(f"Not found titles also saved to NotFound.txt")


if __name__ == "__main__":
    # Change query file to Query.xlsx or query.txt as needed
    compare('Query.xlsx', 'Merge.xlsx')