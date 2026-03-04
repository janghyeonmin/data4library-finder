---
name: manage-git-history
description: Orchestrates the secure synchronization and archival of code changes to remote repositories with professional commit standards.
---

# Manage Git History

This skill ensures that project progress is reliably preserved and synchronized with remote storage (e.g., GitHub) using clear and actionable version control patterns.

## When to use this skill
- When a task or sub-task reaches a milestone and needs to be permanently recorded.
- When local changes need to be synchronized with the `origin/main` branch.
- To maintain a professional and traceable history of modifications with structured commit messages.

## How to use it
The process involves auditing changes, staging relevant files, and performing an atomic commit followed by a push to the remote repository.

### Procedure
1. **Audit Changes**: Verify modified files using `git status` and `git diff`.
2. **Atomic Staging**: Use `git add` to group related changes.
3. **Structured Committing**: Write a commit message following the project's conventional prefixing (e.g., `feat:`, `fix:`, `refactor:`, `style:`).
4. **Synchronization**: Push the committed history to the designated remote branch.

### Integrity Checklist
- [ ] Are all unintended or sensitive files (e.g., `.env`, local logs) excluded?
- [ ] Does the commit message accurately and concisely describe the primary change?
- [ ] Is the remote synchronization successful without merge conflicts?
