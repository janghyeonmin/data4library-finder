---
name: extract-chapters-from-scripture
description: Separates chapters from scripture HTML files and structures the data into a usable JSON format.
---

# Scripture Chapter Extraction

This skill parses raw HTML sources to extract and structure book, chapter, and verse content into an intermediate JSON schema.

## When to use this skill
- When you need to extract individual chapter data from raw Bible HTML files.
- To organize scripture text and verse markers into a database-ready structure.
- As the first step in the data ingestion pipeline before refinement or adaptation.

## How to use it
Analyze the source HTML structure to identify chapter boundaries and verse patterns, then serialize the extracted content.

### Execution Steps
1. Identify chapter delimiters within the source HTML.
2. Extract verses within each chapter using regex patterns.
3. Save the structured data to `results/build/raw_chapters.json`.

### Integrity Constraints
- [ ] Ensure all 66 books are present in the output.
- [ ] Verify the accuracy of verse-to-text separation.
- [ ] Confirm no data loss occurs during HTML entity decoding.
