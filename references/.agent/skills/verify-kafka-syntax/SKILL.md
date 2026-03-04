---
name: verify-kafka-syntax
description: Verifies the results from the Kafka pipeline and generates a final status report. Use this to confirm that the analysis is fully completed.
---

# Post-Process Integrity Auditor

This skill performs a rigorous quality audit of the serialized analysis outputs, ensuring the integrity and freshness of the distributed computation.

## When to use this skill
- **Coverage Validation**: To confirm that every input record from the master ledger has a corresponding analysis fragment in storage.
- **Freshness Audit**: To verify that retrieved artifacts are from the current pipeline session.
- **Compliance Reporting**: To generate a finalized status report for project verification.

## How to use it
The auditor cross-references the master metadata ledger with physical storage artifacts to generate a coverage summary.

### Execution Procedure
1. **Artifact Discovery**: Query the output vault for available grammar analysis fragments.
2. **Integrity Check**: Validate existence and timestamps against the master ledger.
3. **Reporting**: Consolidate findings into a structured compliance report.

### Technical Asset
- **Main Script**: `scripts/verifier.py`

### Integrity Checklist
- [ ] Are all result files named according to project standards?
- [ ] Do timestamps align with the pipeline execution window?
- [ ] Is the final report transparent regarding processing coverage?
