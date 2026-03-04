---
name: transform-loan-data
description: Renames CSV columns to English, filters out non-English books based on ISBN/Title, and saves to the build directory.
---

# Loan Data Transformation Skill

This skill performs schema normalization and language filtering on raw library loan CSVs.

## When to use this skill
- Use this to prepare library loan data for high-density linguistic discovery or dashboarding.
- Use this to filter out noise (Korean-only books) from English library datasets.

## How to use it
The skill processes all CSVs in a month-specific subfolder.

### Technical Grounding
- **Script Location**: `scripts/transform_loan_data.py`
- **Execution**: `python3 scripts/transform_loan_data.py <YYYYMM>` (e.g., `202602`)
- **Input Path**: `data/data4library/loans/{YYYYMM}/*.csv`
- **Output Path**: `results/build/data4library/loans/{YYYYMM}/data4library_loans_{LibID}_{YYYYMM}.csv`

## Filtering Logic
The skill uses a `LanguageFilter` to identify and remove likely Korean books:
1.  **ISBN Check**: Matches ISBNs starting with `979` or `9788` (assigned to South Korea).
2.  **Title Check**: Searches for Korean characters (`[가-힣]`) in the title.
3.  **Result**: Rows are ONLY dropped if both conditions are met. English titles with these ISBNs (e.g., local English publications) are preserved.

## Column Mapping (snake_case)
| Raw (Korean) | Transformed (snake_case) |
| :--- | :--- |
| 번호 | number |
| ISBN | isbn |
| 세트 ISBN | set_isbn |
| 도서명 | title |
| ... | ... |
(See README.md for full mapping)
