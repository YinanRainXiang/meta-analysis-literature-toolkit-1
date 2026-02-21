# metaanalysis-toolkit
## 🔍 What This Toolkit Does
When conducting a meta-analysis, you may need to:
- identify overlapping and unique records retrieved from different databases(like Web of Science, AGRICOLA)
- check whether your existing reference list is indexed in a target database
- merge and manage citation files
- Kappa test


## Data Source Notes
[Web of Science](https://www.webofscience.com/)
Export records in Excel (.xlsx) format and ensure the Abstract field is selected.
Each export is limited to 1,000 records. Output files are automatically named with the prefix save (e.g., savedrecs.xlsx, savedrecs(1).xlsx).




## Scripts
| Scripts | Functions |
|------|------|
| `merge_excel.py` | Merge multiple WoS-exported save*.xlsx files into a single Merge.xlsx file|
| `compare_excel.py` | Compare records from two databases and output matched and unique entries|
|`compare_excel_fuzzy.py` | Compare a query list (xlsx or txt) against Merge.xlsx using fuzzy matching — ignores differences in case, punctuation, and whitespace. Spelling differences are not allowed.|
| `random_sample.py` | Randomly sample N records from a Zotero-exported CSV |
| `csv_to_ris.py` | Convert a CSV file to RIS format for import into Zotero or Endnote |

## Workflow
### Database comparison
1. Export from WoS → multiple save*.xlsx files
2. Run `merge_excel.py` → `Merge.xlsx`
3. Run `compare_excel.py` or `compare_excel_fuzzy.py`

### Kappa test sampling
1. Export your full library from Zotero as CSV
2. Run `random_sample.py` → `Kappa_Sample_200.xlsx`
3. Run `csv_to_ris.py` → .ris file for Zotero import

## Requirements

```bash
pip install pandas openpyxl
```
---

## Support
If this helped your research, feel free to [buy me a coffee](https://www.buymeacoffee.com/wyqnulln) ☕


## 中文注释

### 数据来源
Web of Science
- 导出格式请选择 **Excel (.xlsx)**，并勾选包含 **Abstract** 字段
- 每次最多导出 1000 条，多次导出的文件名默认以 **`save`** 开头（如 `savedrecs.xlsx`、`savedrecs(1).xlsx`）

### 脚本说明
| 脚本 | 功能 |
|------|------|
| `merge_excel.py` | 合并多个 WoS 导出的 save*.xlsx 文件，生成 Merge.xlsx |
| `compare_excel.py` | 比较两个数据库的文献，输出匹配和独有的记录 |
|`compare_excel_fuzzy.py` |模糊查询两组文献，输出匹配和独有的记录，忽略空格、大小写、所有非 a-z / 0-9 的字符。不允许单词拼写差异 |
| `random_sample.py` | 从 Zotero 导出的 CSV 中随机抽取 N 条文献记录 |
| `csv_to_ris.py` | 将 CSV 文件转换为 RIS 格式，以便导入 Zotero 或 EndNote |

