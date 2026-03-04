---
name: export-chapter-analysis-reports
description: Normalizes and exports merged chapter analysis data to CSV and JSON formats.
---

# Export Chapter Analysis Reports

This skill handles the final serialization of aggregated data, ensuring it follows the project's official naming conventions and accessibility standards for cross-platform use.

## When to use this skill
- When you need to persist the aggregated chapter metrics to disk.
- To generate the master data files (`king_james_bible_chapter_analysis_2022.csv/json`) used by the dashboarding engine.

## How to use it
The skill takes a validated Pandas DataFrame from the aggregation step and writes it to the designated storage path in multiple formats.

### Main Script
`scripts/export_chapter_analysis_reports.py`

### Output Assets
- `results/chapters/king_james_bible_chapter_analysis_2022.csv`
- `results/chapters/king_james_bible_chapter_analysis_2022.json`
