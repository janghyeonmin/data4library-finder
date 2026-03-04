---
description: Validates the structural integrity and encoding of CSV datasets to ensure artifact quality.
---

# Dataset Integrity & Quality Audit Workflow

This workflow orchestrates the verification of CSV datasets within the library-finder ecosystem to ensure structural consistency and encoding accuracy.

## Initialization & Foundation Phase
1. **Target Identification**: Identify the specific CSV dataset requiring validation within the workspace.
2. **Environment Preparation**: Ensure the necessary validation environment and specialist assets are available.

## Artifact Integrity & Quality Audit
1. **Structural Verification**: Perform a high-density audit of the dataset's row-column consistency. Every record must align perfectly with the defined schema header.
2. **Encoding Verification**: Validate that the dataset adheres to the standard UTF-8 encoding to prevent data corruption or character breakage in multilingual contexts.
3. **Error Logging**: In the event of integrity failures, document the specific variance points (line numbers and column discrepancies).

## Data Normalization & Project Completion
1. **Status Reporting**: Generate a final report summarizing the dataset's integrity status.
2. **Downstream Ready Confirmation**: Confirm if the dataset is ready for subsequent ETL orchestration or distributed pipeline dispatch.
