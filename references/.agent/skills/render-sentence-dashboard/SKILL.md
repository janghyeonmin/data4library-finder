---
name: render-sentence-dashboard
description: Generates an interactive HTML dashboard for sentence-level linguistic analysis of scripture.
---

# Render Sentence Dashboard

This skill creates a comprehensive visualization for sentence-level metrics, allowing deep-dive analysis of scripture at the most granular grammatical level.

## When to use this skill
- When you need to visualize sentence-level linguistic distribution across different Bible books.
- When you want to explore 어휘(lexical) and 구문(syntactic) complexity using interactive charts (Chart.js).
- When a detailed breakdown of sentence attributes (difficulty, word count, grammar ratio) is required in a tabular format.

## How to use it
Run the main Python script to orchestrate the loading of partitioned sentence data and rendering via Jinja2.

### Execution Command
```bash
python3 .agent/skills/render-sentence-dashboard/scripts/render_sentence_dashboard.py
```

### Data Assets
- **Input Data**:
    - `results/chapters/king_james_bible_chapter_analysis_2022.json`: Core book metadata.
    - `results/sentences/[book_id]/king_james_bible_sentence_analysis_[book_id].json`: Granular sentence metrics.
    - `results/sentences/[book_id]/king_james_bible_verse_analysis_[book_id].json`: Verse-level aggregation.
- **Template**:
    - `.agent/skills/render-sentence-dashboard/resources/templates/dashboard_template.html`: UI structure and styles.
- **Output**:
    - `results/sentences/king_james_bible_sentence_analysis.html`: The final standalone dashboard.
