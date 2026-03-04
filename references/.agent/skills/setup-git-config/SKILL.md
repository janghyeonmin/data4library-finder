---
name: setup-git-config
description: Configures the local Git environment with project-specific identity markers and exclusion rules for workspace integrity.
---

# Setup Git Configuration

This skill establishes the foundational version control environment required for collaborative engineering, ensuring identity consistency and repository cleanliness.

## When to use this skill
- When initializing a new Git repository within a workspace.
- To configure or update the committer's identity (Name and Email) to match organizational standards.
- To establish robust `.gitignore` protections against system and temporary files.

## How to use it
The configuration is applied using standard Git porcelain commands and template generation for exclusion manifests.

### Procedure
1. **Identity Configuration**: Set the local `user.name` (e.g., `Hyeon-Min Jang`) and `user.email` (e.g., `jang94@chaeks.com`).
2. **Remote Attachment**: Link the local directory to the organizational remote repository using secure SSH protocols.
3. **Exclusion Setup**: Generate or update the `.gitignore` file to protect the repository from metadata, virtual environments, and platform-specific artifacts (e.g., `.DS_Store`).

### Validation Checklist
- [ ] Is the identity configuration correctly reflected in `git config --list`?
- [ ] Does the SSH remote URL follow the organizational pattern?
- [ ] Are the required exclusion rules correctly placed in the root `.gitignore` file?
