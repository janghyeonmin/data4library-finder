# 🤖 Agent Orchestration Guide (Workflows & Skills)

This document defines the architectural standards for creating, refactoring, and maintaining the project's orchestration layer. It is designed to ensure that the agent can operate at a high level of autonomy while strictly adhering to technical standards.

## 1. Orchestration Architecture

The system is built on a three-tier hierarchical architecture:

| Component | Responsibility | Analog | Focus |
| :--- | :--- | :--- | :--- |
| **Workflow** | Define the goal and high-level process. | **Goal/Map** | Intent & Outcomes |
| **Skill** | Provide capabilities and step-by-step instructions. | **Handbook** | Logic & Checklists |
| **Rules** | Define global constraints and project policies. | **Constitution** | Standards & Safety |
| **Scripts** | Perform actual technical execution (Engine). | **Engine** | Implementation |

### The Relationship Chain
1. **Discovery**: User provides a natural language intent. The agent checks **Workflows** to see if a matching process exists.
2. **Activation**: Based on the workflow's intent, the agent "discovers" and reads the relevant **Skill(s)**.
3. **Execution**: The agent follows the **Skill Instructions** (Instructions) and invokes **Scripts** (using `--help` first) while respecting the **Rules**.

---

## 2. Lessons from Refactoring (Anti-Patterns vs. Best Practices)

### ❌ Anti-Pattern: Technical Script Control
Initial implementations often treat workflows as "Script Orchestrators":
- **Problem**: Workflows contain hardcoded paths (`python3 path/to/script.py`) and `// turbo` instructions.
- **Consequence**: The agent becomes a "Script Runner" rather than a "Reasoning Agent." If the script path changes, the workflow breaks.
- **Problem**: Skills are just logical folders for scripts.

### ✅ Best Practice: Human-Centric Instructional Delegation
Refactored systems treat workflows as "Process Guides":
- **Workflow**: Describes **intentionality** (e.g., "Prepare the environment") without mentioning technical implementation.
- **Skill**: Acts as a **Technical Handbook**. It houses the specific configurations (e.g., `.gitignore` content) and step-by-step checklists that the agent follows.

---

## 3. Component Creation Guide

### A. Creating a Workflow (`.agent/workflows/*.md`)
Workflows should be strictly human-centric.
- **Do**: Use goal-oriented language (e.g., "Perform diagnostic audit").
- **Do**: List high-level steps (1. Prepare, 2. Execute, 3. Review).
- **Don't**: Include script names, file paths, or shell commands.
- **Don't**: Use `// turbo` unless executing a deterministic, non-destructive step.

### B. Creating a Skill Handbook (`.agent/skills/*/SKILL.md`)
Skills must provide enough context for the agent to complete the task autonomously.
- **YAML Frontmatter**: Use keyword-rich descriptions for discovery.
- **Section: When to use**: Define "Activation Triggers" clearly.
- **Section: Instructions**: provide "Cheatsheet-style" steps.
- **Section: Technical Standards**: House actual data (e.g., Git identity, template code) here.
- **Section: Checklist**: Provide a final verification list.

### C. Creating Internal Scripts (`scripts/`)
Scripts within a skill should be "Black Boxes".
- **Self-Documenting**: Always implement a robust `--help` message.
- **Focused**: One script should do one thing well (engine-style).
- **Agnostic**: Scripts should handle data, while the SKILL.md handles the decision of *which* script to run.

---

## 4. Relationship between Elements

```mermaid
graph TD
    User([User Request]) --> W[Workflow: Intent Discovery]
    W --> S[Skill: Handbook Activation]
    S --> Rules{Rules check}
    S --> Checklist[Checklist Validation]
    S --> Script[Script Execution/Engine]
    Script --> Outcome[Goal Achieved]
```

## 5. Summary Checklist for Quality
- [ ] Is the Workflow language evocative enough for an agent to "find" it?
- [ ] Does the Skill contain all the "technical context" (constants, templates) needed?
- [ ] Are technical implementation details (paths) hidden from the Workflow?
- [ ] Do scripts have `--help` messages that an agent can read?

---
© 2026 CHAEKS All Rights Reserved | Topic 2022 Framework
