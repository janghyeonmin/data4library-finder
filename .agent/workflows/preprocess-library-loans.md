---
description: Monthly Pre-processing Pipeline for English Library Loan Data
---

# Workflow: Preprocess Library Loans

This workflow orchestrates the auditing, cleaning, and transformation of monthly library loan datasets to prepare them for linguistic analysis.

## Prerequisites
- **Library Metadata**: `data/build/korean_english_libraries.csv` must be up to date.
- **Raw Data**: CSV files must be placed in `data/data4library/loans/{YYYYMM}/`.

## Steps

### 1. Audit Dataset Integrity
Verify if all registered libraries have submitted their data for the specified month.
```bash
python3 .agent/skills/audit-library-loans/scripts/audit_library_loans.py <YYYYMM>
```

### 2. Normalize Encodings (Optional but Recommended)
Check and convert UTF-8 BOM encoding to avoid parsing errors.
```bash
# Example for batch processing multiple files
python3 .agent/skills/convert-bom-to-utf8/scripts/convert_bom_to_utf8.py data/data4library/loans/<YYYYMM>/*.csv
```

### 3. Transform and Filter Data
Execute the core ETL process to map columns to English and filter non-English books.
```bash
python3 .agent/skills/transform-loan-data/scripts/transform_loan_data.py <YYYYMM>
```

## Post-processing Verification
Check the generated files in `results/build/data4library/loans/{YYYYMM}/` to ensure:
- Filenames follow the `data4library_loans_{LibID}_{YYYYMM}.csv` pattern.
- Column headers are in English.
- Row counts are reduced (due to language filtering).
