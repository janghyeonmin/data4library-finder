# 📖 Workflow Writing Guidelines: Narrative Orchestration

This document establishes the standards for writing **Agent Workflows**. Workflows are high-level project-level orchestration reports designed for agent inference.

> [!IMPORTANT]
> **Scope Warning**: This guide is exclusively for the **Narrative Orchestration (Workflows)** layer. 
> For technical grounding, capability definitions, and asset mapping, refer **ONLY** to the separate [**`skills_guideline.md`**]standard. Do not apply the rules of this document to Skill development.

---

## 1. The Specialist-to-Specialist Voice

A workflow should be written as a professional execution request from a Project Lead or Lead Engineer to a competent peer. The tone must be:
- **Compressed**: Concise and high-density terminology.
- **Formal**: Avoiding casual or poetic metaphors in favor of engineering rigor.
- **Action-Oriented**: Focused on moving data through its lifecycle.

### ✅ Specialist Terminology Standards
| Traditional Concept | Specialist Standard Language |
| --- | --- |
| "Starting / Setup" | **Initialization & Foundation Phase** |
| "Moving / Processing" | **Dataset Normalization & ETL Orchestration** |
| "Calling API" | **Distributed Pipeline Dispatch & Ingestion** |
| "Checking Success" | **Artifact Integrity & Quality Audit** |
| "Finished" | **Project Completion & Final Reporting** |

---

## 2. Narrative Purity (Mandatory Prohibitions)

To maintain the orchestration layer's focus on "What" and "Why," the following technical noise is **STRICTLY PROHIBITED**:

- **NO Script Filenames**: Do not mention `.py`, `.js`, or any specific executable file (e.g., `api_caller.py`).
- **NO Directory Paths**: Avoid local directory references (e.g., `/data/build/`).
- **NO Shell Commands**: Never include `python3 ...`, `bash ...`, or any backtick-enclosed commands.
- **NO Execution Blocks**: Avoid specific "Execution" or "실행하기" sections containing code.
- **NO Meta-Instructions**: Do not use `// turbo` or other agent-specific execution flags within the journey narrative.

---

## 3. Semantic Inference & Mapping

The goal of a workflow is to provide enough contextual information so that the agent can logically **infer** which capability (Skill) to engage.

- **Describe the Phase**: Focus on the operational goal (e.g., "Ensuring the integrity of the distributed analysis output").
- **Delegate the 'How'**: The agent will look into the **Skills** directory to find the technical assets (grounded by `skills_guideline.md`) required to achieve that goal.

---

## 4. Operational Checklist for Workflow Authors

- [ ] Is the narrative free of all technical file names and paths?
- [ ] Is the tone professional and consistent with Data Engineering/Linguistics standards?
- [ ] Are the operational phases clearly defined as high-level objectives?
- [ ] Can an agent logically map these phases to existing Skills?
- [ ] Have you ensured no Skill-related technical grounding is accidentally mixed into this narrative?
