<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-03-17 | Updated: 2026-03-17 -->

# .agent — Antigravity Kit Core Framework

## Purpose
The central framework directory for the Antigravity Kit. Contains all specialist agent definitions, skill modules, workflow slash commands, validation scripts, shared UI/UX data assets, and global rules. This is the authoritative source for agent behaviors and capabilities.

## Key Files

| File | Description |
|------|-------------|
| `ARCHITECTURE.md` | **Start here** — master reference for all 20 agents, 36 skills, 11 workflows, and scripts |
| `mcp_config.json` | MCP server configuration for external tool integrations |
| `rules/GEMINI.md` | Global behavioral rules applied to Gemini model interactions |

## Subdirectories

| Directory | Purpose |
|-----------|---------|
| `agents/` | 20 specialist agent persona definitions (see `agents/AGENTS.md`) |
| `skills/` | 36+ modular skill knowledge modules (see `skills/AGENTS.md`) |
| `workflows/` | 11 slash command workflow definitions (see `workflows/AGENTS.md`) |
| `scripts/` | Master validation scripts (`checklist.py`, `verify_all.py`) |
| `rules/` | Global rules applied across all agents |
| `.shared/` | Shared assets — UI/UX design data (50 styles, 21 palettes, 50 fonts) |

## For AI Agents

### Working In This Directory
- Always read `ARCHITECTURE.md` first to understand the full system before modifying any component
- Agent files in `agents/` use YAML frontmatter with `name`, `description`, `tools`, `model`, and `skills` fields
- Skills follow the structure: `skill-name/SKILL.md` + optional `scripts/`, `references/`, `assets/`
- When adding an agent, register it in `ARCHITECTURE.md`'s agent table
- The `orchestrator` agent is the entry point for multi-domain tasks — do not bypass it for complex work

### Agent Routing Quick Reference

| Need | Use Agent | Key Skills |
|------|-----------|-----------|
| Web frontend | `frontend-specialist` | react-best-practices, tailwind-patterns |
| Backend/API | `backend-specialist` | api-patterns, nodejs-best-practices |
| Database | `database-architect` | database-design, prisma-expert |
| Security audit | `security-auditor` | vulnerability-scanner |
| Pen testing | `penetration-tester` | red-team-tactics |
| Testing | `test-engineer` | testing-patterns, webapp-testing |
| Debugging | `debugger` | systematic-debugging |
| DevOps | `devops-engineer` | deployment-procedures, docker-expert |
| Mobile | `mobile-developer` | mobile-design |
| Planning | `project-planner` | brainstorming, plan-writing |
| Multi-domain | `orchestrator` | parallel-agents, behavioral-modes |

### Testing Requirements
```bash
python .agent/scripts/checklist.py .       # Security, lint, types, schema, tests, UX, SEO
python .agent/scripts/verify_all.py . --url http://localhost:3000  # Full suite + Lighthouse + E2E
```

### Common Patterns
- Skill loading: `User Request → Skill Description Match → Load SKILL.md → Read references/ → Read scripts/`
- Agent boundary: each agent owns specific file types (test-engineer owns `*.test.*`, frontend owns `components/**`)

## Dependencies

### Internal
- `agents/` ↔ `skills/` — agents declare which skills they load
- `scripts/` orchestrates skill-level scripts from `skills/*/scripts/`

### External
- Python 3.x — required for validation scripts
- Playwright — required for `verify_all.py` E2E checks

<!-- MANUAL: -->
