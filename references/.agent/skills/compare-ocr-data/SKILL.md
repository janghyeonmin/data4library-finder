---
name: compare-ocr-data
description: Compares two OCR output files (typically .bak and .json) and extracts structural and data differences to specialized diff reports.
---

# OCR Data Comparison Engine

This skill provides robust mechanisms for identifying discrepancies between two OCR-derived datasets, specifically focusing on JSON-structured linguistic metrics.

## When to use this skill
- **Regression Testing**: When comparing new OCR results with historical backups to ensure consistency.
- **Data Integrity Audits**: To verify the success of automated refinement operations across file versions.

## How to use it
The engine performs a deep recursive comparison of JSON structures and generates a standardized discrepancy report.

### Execution Procedure
Run the comparison module providing the source (backup) and target (new) file paths.

### Technical Asset
- **Main Script**: `scripts/diff_tool.py`

### Integrity Checklist
- [ ] Are all detected differences (structural or data-wise) correctly categorized?
- [ ] Is the discrepancy report saved in the designated results directory?
- [ ] Does the report provide actionable insights into the nature of the changes?
