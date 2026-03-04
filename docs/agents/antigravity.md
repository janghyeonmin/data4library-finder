
# 🤖 Agent Manual: Rules & Workflows

This guide explains how to define constraints and automate sequences using **Rules** and **Workflows** to tailor the Agent's behavior to your specific tech stack and style.

---

## 📋 Rules

**Rules** are manually defined constraints that guide the Agent at both local and global levels. They ensure the Agent adheres to your preferred coding standards, architectural patterns, and communication style.

### How to Get Started

1. Click the **"..."** dropdown at the top of the editor's Agent panel.
2. Open the **Customizations** panel and navigate to **Rules**.
3. Select **`+ Global`** for cross-workspace rules or **`+ Workspace`** for project-specific rules.

### Key Specifications

* **Format:** Rules are written as **Markdown (.md)** files.
* **Character Limit:** Up to **12,000 characters** per file.
* **Storage Locations:**
* **Global Rules:** `~/.gemini/GEMINI.md` (Applies everywhere).
* **Workspace Rules:** Located in `.agent/rules/` or the git root.



### Activation Methods

| Method | Description |
| --- | --- |
| **Manual** | Activated only when you explicitly `@mention` the rule in the input box. |
| **Always On** | The rule is persistently applied to every interaction. |
| **Model Decision** | The Agent decides whether to apply the rule based on your natural language description. |
| **Glob** | Applied automatically to files matching specific patterns (e.g., `src/**/*.ts`). |

> [!NOTE]
> **@ Mentions:** You can reference other files within a Rule using `@filename`. The Agent will resolve paths relative to the Rule file, the repository, or as absolute paths.

---

## 🔄 Workflows

**Workflows** are structured sequences of steps designed to automate repetitive tasks, such as deploying services or responding to PR comments. While Rules provide **context**, Workflows provide a **trajectory**.

### Rules vs. Workflows

* **Rules:** Persistent guidance at the **prompt level**.
* **Workflows:** A structured series of actions at the **task level**.

### How to Create & Execute

1. **Creation:** Go to `Customizations` > `Workflows` and click `+ Global` or `+ Workspace`.
2. **Structure:** Each workflow is a Markdown file containing a **Title**, **Description**, and a **Sequence of Steps**.
3. **Execution:** Invoke a workflow in the Agent input box using the **`/workflow-name`** command.

### Workflow Orchestration

Workflows can be nested for complex automation. For example, `/workflow-1` can include instructions to "Call `/workflow-2`". The Agent will process these steps sequentially, performing actions or generating responses as specified in the file.

---

**Would you like me to help you draft your first `.md` rule or a specific automation workflow?**