---
name: audit-library-loans
description: Audits the presence of library loan CSV files for a specific month. Use this to ensure all required datasets from the English Library list are available before processing.
---

# Library Loan Audit Skill

This skill verifies if the required library loan CSV files are present in the designated workspace directory for a specific month.

## When to use this skill
- Use this as the first step in the data pre-processing pipeline.
- Use this to check if any library has failed to provide data for a given month.

## How to use it
The skill compares the files in `data/data4library/loans/{YYYYMM}/` against a master list of libraries in `data/build/korean_english_libraries.csv`.

### Technical Grounding
- **Script Location**: `scripts/audit_library_loans.py`
- **Execution**: `python3 scripts/audit_library_loans.py <YYYYMM>` (e.g., `202602`)
- **Metadata dependency**: Requires `data/build/korean_english_libraries.csv` to exist.

## Audit Criteria
- Does each library in the master list have a corresponding CSV file in the month subfolder?
- Reporting: Lists missing libraries by name and ID.
