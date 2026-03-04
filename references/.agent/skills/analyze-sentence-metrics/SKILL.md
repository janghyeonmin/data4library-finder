---
name: analyze-sentence-metrics
description: Performs sentence-level linguistic analysis, mapping sentence complexity and grammar attributes to scripture verses.
---

# Sentence-Level Analyzer

This skill provides a granular analysis of scripture by examining individual sentences, calculating their complexity, and aggregating these metrics back to the verse and book levels.

## When to use this skill
- When you need to understand the difficulty distribution of sentences within a specific Bible book.
- To generate partitioning data for the sentence-level interactive dashboard.
- When mapping lexical (`words-2022`) and syntactic (`grammar-2022`) metrics to refined text segments.

## How to use it
The skill processes external JSON metrics and matches them against local refined text files using a coordinated ISBN-based lookup.

### Execution Command
```bash
python3 .agent/skills/sentence-level-analyzer/scripts/analyze_sentences.py
```

### Data Asset Mapping
- **Input**:
    - `data/king_james_refined/`: Cleaned text source.
    - `results/words/json/`: Word-level curriculum metrics.
    - `results/grammar/json/`: Sentence-level grammar metrics.
- **Output**:
    - `results/sentences/`: Partitioned CSV/JSON results stored by book ID.

### Metrics Extracted
- **Sentence Level**: Elementary ratio for both vocabulary and grammar.
- **Difficulty Mode**: Identifies the most frequent difficulty level within each verse.
- **Word Density**: Exact word counts and grammar density per sentence.
