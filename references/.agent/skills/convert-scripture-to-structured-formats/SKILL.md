---
name: convert-scripture-to-structured-formats
description: Transforms refined scripture data into standardized TXT and structured XML formats for cross-platform delivery.
---

# Scripture Format Conversion

This skill converts intermediate JSON datasets into finalized, human-readable TXT files and machine-parseable XML manifests, ensuring broad compatibility for delivery.

## When to use this skill
- When generating the final production-ready scripture assets from the processing pipeline.
- To produce readability-focused TXT outputs and schema-enforced XML representations.
- When standardized file naming and chapter indexing are required for external delivery.

## How to use it
The conversion logic maps JSON objects to specific file templates, applying project-standard naming conventions (`{sequence}_{id}`).

### Procedure
1. Load structured scripture data from `results/build/raw_chapters.json`.
2. Iterate through each book and chapter, generating separate TXT and XML files.
3. For XML generation, assign unique reference (ref) attributes to each verse.
4. Normalize all filenames according to the established project sequence.

### Validation Checklist
- [ ] Confirm the target output directories contain the expected number of files.
- [ ] Verify that all XML outputs are well-formed and valid against the project schema.
- [ ] Ensure the TXT outputs maintain high readability and proper line breaks.
