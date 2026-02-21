import pandas as pd
import os

# ============================================================
# Merge Web of Science exported save*.xlsx files
#
# Usage:
#   Place all save*.xlsx files in the same folder and run this script.
#
# Output:
#   Merge.xlsx
# ============================================================

# Get current working directory
folder_path = os.getcwd()

# Empty DataFrame to store merged data
merged_data = pd.DataFrame()
merged_count = 0

# Find and merge all save*.xlsx files
for file in sorted(os.listdir(folder_path)):
    if file.startswith("save") and (file.endswith(".xlsx") or file.endswith(".xls")):
        file_path = os.path.join(folder_path, file)
        print(f"Reading: {file}")
        data = pd.read_excel(file_path)
        merged_data = pd.concat([merged_data, data], ignore_index=True)
        merged_count += 1

if merged_count == 0:
    print("No save*.xlsx files found. Please check your folder.")
else:
    merged_data.to_excel("Merge.xlsx", index=False)
    print(f"\nDone: {merged_count} files merged, {len(merged_data)} records total.")
    print("Output: Merge.xlsx")