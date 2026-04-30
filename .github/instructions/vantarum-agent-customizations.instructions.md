---
description: "Use when creating or updating project agent customizations for this workspace: AGENTS.md, Copilot instructions, skills, prompts, agents, hooks, or .github customization files."
name: "Vantarum Agent Customizations"
applyTo:
  - "AGENTS.md"
  - ".github/**/*.md"
  - ".github/**/*.json"
---

# Vantarum Agent Customization Rules

- Use workspace-scoped customizations under `.github/` for project/team behavior.
- Keep root `AGENTS.md` concise and evergreen; put task-specific procedures in `.github/skills/` or `.github/instructions/`.
- Use `.github/instructions/*.instructions.md` for persistent file/task rules. Keep one concern per file and avoid overly broad `applyTo: "**"`.
- Use `.github/skills/<skill-name>/SKILL.md` for reusable multi-step workflows. The folder name must match the `name` field.
- Quote YAML descriptions containing colons, for example `description: "Use when: ..."`.
- Include trigger keywords in `description`; this is the discovery surface for future agents.
- Avoid duplicating long project docs in customization files. Link to `AGENTS.md`, `00_System/`, or skill resources when possible.
- After adding customization Markdown, run sidecar validation to ensure customization folders remain excluded from game-object indexing.
