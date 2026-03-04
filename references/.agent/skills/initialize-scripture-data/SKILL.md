---
name: initialize-scripture-data
description: Orchestrates the transformation of raw scripture data into a flattened directory structure and generates a centralized ISBN metadata ledger for pipeline synchronization.
---

# Linguistic Data Orchestrator

This skill handles the structural alignment of distributed scripture datasets, establishing a unified foundation for downstream linguistic analysis.

## When to use this skill
- **Dataset Normalization**: When source text files are nested in disparate subdirectories and require flattening for engine consumption.
- **Metadata Synchronization**: To map 13-digit ISBN identifiers to relative file paths.
- **Pipeline Initialization**: Prior to starting distributed analysis workloads.

## How to use it
Flatten the source hierarchy into consolidated storage and generate a serialized metadata ledger for pipeline coordination.

### Execution Procedure
1. **Flattening**: Traverse the source directory and move files to the consolidated high-throughput folder.
2. **Schema Mapping**: Extract ISBN keys from filenames and populate the metadata ledger.
3. **Validation**: Audit the newly initialized data architecture against project configuration.

### Technical Asset
- **Main Script**: `scripts/flatten_king_james.py`

### Integrity Checklist
- [ ] Are all scripture chapters present in the target directory?
- [ ] Is the metadata ledger populated with valid 13-digit ISBN keys?
- [ ] Does the configuration align with the generated architecture?
