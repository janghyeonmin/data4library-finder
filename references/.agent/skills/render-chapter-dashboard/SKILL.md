---
name: render-chapter-dashboard
description: Generates a premium interactive HTML visualization dashboard based on chapter-level linguistic analysis data.
---

# Render Chapter Dashboard

This skill transforms linguistic analysis results into a high-end, interactive web dashboard for visualizing scripture metrics.

## When to use this skill
- When you need to generate a visual report of chapter-level linguistic statistics.
- When you want to provide an interactive interface for exploring Bible metrics like readability, sentence complexity, and word distribution.
- After running the `aggregate-chapter-metrics` skill to finalize the reporting pipeline.

## How to use it
The skill uses Jinja2 to inject processed JSON data into a standardized HTML template.

### Execution Command
```bash
python3 .agent/skills/render-chapter-dashboard/scripts/render_chapter_dashboard.py
```

### Technical Assets
- **Main Script**: `scripts/render_chapter_dashboard.py`
- **Dashboard Template**: `resources/templates/dashboard_template.html`

### Input/Output Mapping
- **Input**:
    - `results/chapters/king_james_bible_chapter_analysis_2022.json`
    - Summary statistics calculated by the `aggregate-chapter-metrics` skill.
- **Output**:
    - `results/chapters/king_james_bible_chapter_analysis_2022.html`
