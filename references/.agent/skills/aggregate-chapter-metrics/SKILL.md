---
name: aggregate-chapter-metrics
description: Merges basic linguistic statistics with detailed grammar and word analysis results into a unified dataset for reporting.
---

# Aggregate Chapter Metrics

This skill is responsible for consolidating distributed analysis data into a single, structured dataset. It maps chapter-level metadata to granular ISBN-based metrics.

## When to use this skill
- When you need to merge `linguistic_stats.json` with individual ISBN analysis results.
- When preparing a unified DataFrame for export or dashboard rendering.
- To ensure all curriculum-related metrics (grammar ratios, word counts) are correctly aligned with book and chapter metadata.

## How to use it
The skill processes independent JSON files and performs a join operation using the 13-digit ISBN as the primary key.

### Execution Script
- **Main Script**: `scripts/aggregate_chapter_metrics.py`
- **Input Data**: 
    - `data/raw/linguistic_stats.json` (Chapter metadata)
    - `results/grammar/json/` (Grammar metrics)
    - `results/words/json/` (Word metrics)

### Key Transformation Logic
- **Data Normalization**: Fixes missing values and ensures consistent data types.
- **Testament Mapping**: Assigns 'Old Testament' or 'New Testament' based on book ID.
- **Metric Calculation**: Calculates derived ratios such as average verse length and curriculum category distributions.
