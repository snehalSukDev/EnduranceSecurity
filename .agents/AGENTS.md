<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-03-17 | Updated: 2026-03-17 -->

# .agents — oh-my-claudecode Skill Library

## Purpose
Large repository of ~500+ installed oh-my-claudecode skill modules sourced from the `sickn33/antigravity-awesome-skills` GitHub registry. Each subdirectory is a named skill containing at minimum a `SKILL.md` file with metadata and instructions, plus optional `scripts/`, `references/`, and `assets/`. Skills are version-pinned via `../skills-lock.json`.

## Structure
Each skill follows the convention:
```
skill-name/
├── SKILL.md          # (Required) Metadata, trigger patterns, instructions
├── scripts/          # (Optional) Python/Bash execution scripts
├── references/       # (Optional) Templates, reference docs
└── assets/           # (Optional) Images, logos
```

## Key Skill Categories

| Category | Example Skills |
|----------|---------------|
| **AI/Agent Dev** | `agent-orchestrator`, `ai-agent-development`, `autonomous-agents`, `crewai`, `langgraph` |
| **Azure AI** | `azure-ai-projects-py`, `azure-ai-openai-dotnet`, `azure-ai-vision-imageanalysis-py` (100+ skills) |
| **Frontend** | `react-best-practices`, `nextjs-best-practices`, `tailwind-patterns`, `shadcn`, `angular` |
| **Backend** | `fastapi-pro`, `nestjs-expert`, `nodejs-best-practices`, `django-pro`, `golang-pro` |
| **Database** | `postgres-best-practices`, `prisma-expert`, `database-design`, `mongodb` |
| **DevOps** | `docker-expert`, `kubernetes-architect`, `terraform-specialist`, `github-actions-templates` |
| **Security** | `vulnerability-scanner`, `red-team-tactics`, `pentest-checklist`, `owasp-testing` |
| **Testing** | `testing-patterns`, `playwright-skill`, `tdd-workflow`, `webapp-testing` |
| **Integrations** | `stripe-automation`, `hubspot-automation`, `salesforce-automation`, `slack-automation` |
| **Mobile** | `flutter-expert`, `react-native-architecture`, `swiftui-expert-skill`, `expo-deployment` |
| **SEO** | `seo-fundamentals`, `seo-content-writer`, `geo-fundamentals`, `schema-markup` |
| **OMC/Claude** | `oh-my-claudecode` skills for orchestration, planning, review, and agent workflows |

## For AI Agents

### Working In This Directory
- Skills here are installed and managed by OMC — do not manually edit or delete skill directories
- To install new skills: use `omc skill install <skill-name>` or the `skill-installer` skill
- To find a skill: search by keyword in skill names or use the `skill-scanner` / `find-skills` skills
- Skills with `AGENTS.md` files (e.g., `dbos-golang`, `react-best-practices`, `postgres-best-practices`) have their own subdirectory documentation
- The `antigravity-skill-orchestrator` and `antigravity-workflows` skills provide meta-orchestration for this library

### Finding the Right Skill
- Naming convention: `domain-action` (e.g., `stripe-automation`, `react-best-practices`)
- Compound skills: `category-subcategory-action` (e.g., `azure-ai-projects-py`, `tdd-workflows-tdd-cycle`)
- Check `../skills-lock.json` for exact installed versions and source hashes

## Dependencies

### External
- `sickn33/antigravity-awesome-skills` — GitHub source registry for all skills
- `../skills-lock.json` — version lock file for reproducible installs

<!-- MANUAL: -->
