---
name: convert-bom-to-utf8
description: Detects and removes UTF-8 BOM from CSV files to ensure compatibility with standard processing tools.
---

# UTF-8 BOM Conversion Skill

Certain Excel-generated or Windows-formatted CSV files include a Byte Order Mark (BOM). This skill detects those marks and converts the files to standard UTF-8.

## When to use this skill
- Use this when Python CSV readers or database importers throw "odd character" errors at the start of the file.
- Use this to normalize data encodings across the workspace.

## How to use it
Pass one or more file paths to the conversion script.

### Technical Grounding
- **Script Location**: `scripts/convert_bom_to_utf8.py`
- **Execution**: `python3 scripts/convert_bom_to_utf8.py <path_to_csv>`
- **Logic**: Reads with `utf-8-sig` encoding and writes as `utf-8`.

## Best Practices
- Run this on raw data immediately after the audit phase.
- It is safe to run on files that don't have a BOM; it will simply check and do nothing if no BOM is found.
