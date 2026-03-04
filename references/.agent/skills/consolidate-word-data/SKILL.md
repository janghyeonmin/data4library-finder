---
name: consolidate-word-data
description: Aggregates word-level data from individual chapter analysis into book, group, and master ledgers.
---

# Word Ledger Generator

This skill consolidates isolated word analysis results into unified ledgers, providing a comprehensive view of vocabulary distribution and grading across the scripture.

## When to use this skill
- When you need to compile a master list of all unique words found in the KJV Bible.
- To group vocabulary by curriculum difficulty levels (Elementary, Middle, High, etc.).
- When creating book-specific vocabulary lists for targeted study analysis.

## How to use it
The generator scans individual chapter analysis files and references the master ISBN list to build a high-fidelity relationship map between words and their locations.

### Execution Command
```bash
python3 .agent/skills/word-ledger-generator/scripts/generate_word_ledgers.py
```

### Generated Assets
1. `king_james_bible_word_by_book.json`: Word lists partitioned by Bible book.
2. `king_james_bible_word_by_group.json`: Vocabulary grouped by curriculum level.
3. `king_james_bible_word_data.json`: The master word ledger containing frequency and occurrence metadata.

### Data Standards
All occurrences are recorded using the standard `BB-CH-VV` format for precise scripture referencing.
