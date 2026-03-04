---
name: refine-scripture-text
description: Maps scripture data to 13-digit curriculum IDs and cleanses text sentences for downstream processing.
---

# Bible Adaptation Engine

This skill transforms raw scripture data into a standardized format compatible with the project's educational curriculum IDs (13 digits).

## When to use this skill
- When you need to split `raw_chapters.json` into individual chapter text files.
- To remove verse markers (e.g., "1:1") from the beginning of scripture sentences.
- When generating standardized 13-digit IDs (`64101010BBCCC`) for file naming and pipeline synchronization.

## How to use it
The engine processes the centralized raw chapter data and applies regex-based cleaning before saving individual files.

### Execution Procedure
1. Load `results/build/raw_chapters.json`.
2. Iterate through each book and chapter to remove verse number prefixes.
3. Generate 13-digit filenames based on the project's mapping logic.
4. Save the refined output to `results/king_james/` in UTF-8 encoding.

### Validation Checklist
- [ ] Verify that exactly 1189 files (total chapters in the Bible) are generated.
- [ ] Ensure all filenames are exactly 13 digits long.
- [ ] Confirm that "1:1" style prefixes are successfully removed from the content.
