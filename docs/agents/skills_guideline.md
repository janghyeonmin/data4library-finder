# 🛠️ Agent Skills

**Skills** are an open standard for extending agent capabilities. A skill is a folder containing a `SKILL.md` file with instructions that the agent can follow when working on specific tasks.

## What are Skills?

Skills are reusable packages of knowledge that extend what the agent can do. Each skill contains:

* **Instructions** for how to approach a specific type of task.
* **Best practices** and conventions to follow.
* **Optional scripts and resources** the agent can use.

When you start a conversation, the agent sees a list of available skills with their names and descriptions. If a skill looks relevant to your task, the agent reads the full instructions and follows them.

---

## Where Skills Live

Antigravity supports two types of skills:

| Location | Scope | Description |
| --- | --- | --- |
| `<workspace-root>/.agent/skills/<skill-folder>/` | **Workspace** | Project-specific workflows (e.g., deployment, testing). |
| `~/.gemini/antigravity/skills/<skill-folder>/` | **Global** | Personal utilities or tools available across all projects. |

---

## Creating a Skill

To create a skill, follow these steps:

1. Create a folder for your skill in one of the skill directories.
2. Add a `SKILL.md` file inside that folder.

### File Structure Example

```text
.agent/skills/
└─── my-skill/
    └─── SKILL.md

```

### The SKILL.md Format

Every skill needs a `SKILL.md` file with YAML frontmatter at the top:

```markdown
---
name: my-skill
description: Helps with a specific task. Use when you need to do X or Y.
---

# My Skill

Detailed instructions for the agent go here.

## When to use this skill
- Use this when...
- This is helpful for...

## How to use it
Step-by-step guidance, conventions, and patterns the agent should follow.

```

### Frontmatter Fields

| Field | Required | Description |
| --- | --- | --- |
| **name** | No | A unique identifier (lowercase, hyphens). Defaults to folder name. |
| **description** | **Yes** | Clear description of what the skill does. The agent uses this to decide when to apply it. |

> [!TIP]
> Write your description in the third person and include keywords (e.g., "Generates unit tests for Python code using pytest conventions").

---

## Skill Folder Structure

While `SKILL.md` is the only required file, you can include additional resources:

```text
.agent/skills/my-skill/
├─── SKILL.md       # Main instructions (required)
├─── scripts/       # Helper scripts (optional)
├─── examples/      # Reference implementations (optional)
└─── resources/     # Templates and other assets (optional)

```

---

## How the Agent Uses Skills

Skills follow a **progressive disclosure** pattern:

1. **Discovery:** The agent sees a list of names and descriptions at the start.
2. **Activation:** If relevant, the agent reads the full `SKILL.md` content.
3. **Execution:** The agent follows the instructions while working on your task.

*Note: The agent usually decides contextually, but you can explicitly mention a skill by name to ensure it is used.*

---

## Best Practices

* **Keep skills focused:** Each skill should do one thing well.
* **Write clear descriptions:** This is the primary trigger for the agent.
* **Use scripts as black boxes:** Encourage the agent to run scripts with `--help` first rather than reading all source code to save context.
* **Include decision trees:** For complex tasks, help the agent choose the right approach based on the situation.

---

## Example: Code Review Skill

```markdown
---
name: code-review
description: Reviews code changes for bugs, style issues, and best practices. Use when reviewing PRs or checking code quality.
---

# Code Review Skill

When reviewing code, follow these steps:

## Review Checklist
1. **Correctness**: Does the code do what it's supposed to?
2. **Edge cases**: Are error conditions handled?
3. **Style**: Does it follow project conventions?
4. **Performance**: Are there obvious inefficiencies?

## How to provide feedback
- Be specific about what needs to change.
- Explain why, not just what.
- Suggest alternatives when possible.

```

---

**Would you like me to help you generate a specific `SKILL.md` template for one of your tasks?**