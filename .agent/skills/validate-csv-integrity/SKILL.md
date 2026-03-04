---
name: validate-csv-integrity
description: Validates the structural integrity and encoding of CSV files. Use this to ensure CSV files are not corrupted and follow a consistent column structure.
---

# CSV Integrity Validation Skill

This skill provides the capability to verify if a CSV file is structurally sound and correctly encoded in UTF-8.

## When to use this skill
- Use this when you need to verify if a newly downloaded or generated CSV file is corrupted.
- Use this before importing CSV data into a database or processing it with other scripts to avoid runtime errors.
- Use this to check for encoding issues (e.g., broken Korean characters).

## How to use it
The skill includes a Python script that checks the encoding and the column count consistency for every row against the header.

### Usage Pattern
1. Locate the CSV file to be validated.
2. Run the validation script using the full path to the CSV file.
3. Review the output for any structural errors or encoding failures.

### Technical Grounding
- **Script Location**: `scripts/validate_csv.py`
- **Execution**: `python3 scripts/validate_csv.py <path_to_csv>`
- **Expected Encoding**: UTF-8
- **Validation Logic**: Every row must have the same number of columns as the header row.

## Best Practices
- Always run this script with the `--help` flag if available to see usage details (though it currently only takes a file path).
- If validation fails, provide the user with the specific line numbers and error types reported by the script.
- For files with encoding errors, check if the file might be using 'cp949' or 'euc-kr' instead of 'utf-8'.
