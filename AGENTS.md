<!-- Generated: 2026-03-17 | Updated: 2026-03-17 -->

# Endurance — Antigravity Kit

## Purpose
The Endurance project is the **Antigravity Kit**: a modular AI agent capability expansion toolkit for Claude Code. It provides 20 specialist agents, 36+ skills, and 11 slash-command workflows that extend Claude's capabilities across the full software development lifecycle. The toolkit is also the home of an extensive oh-my-claudecode skill library (~500+ skills from the `sickn33/antigravity-awesome-skills` registry).

## Key Files

| File | Description |
|------|-------------|
| `skills-lock.json` | oh-my-claudecode skills registry lock file (pinned hashes for all installed skills) |
| `.agent/ARCHITECTURE.md` | Master architecture doc: all agents, skills, workflows, and scripts |
| `.agent/mcp_config.json` | MCP (Model Context Protocol) server configuration |

## Subdirectories

| Directory | Purpose |
|-----------|---------|
| `.agent/` | Core Antigravity Kit framework — agents, skills, workflows, scripts (see `.agent/AGENTS.md`) |
| `.agents/` | Installed oh-my-claudecode skill library (~500+ domain skills, see `.agents/AGENTS.md`) |
| `.claude/` | Claude Code project configuration and state |
| `.kilocode/` | Kilocode IDE configuration (mirrors `.claude/` structure) |
| `.omc/` | oh-my-claudecode runtime state (notepad, project memory, session state) |

## For AI Agents

### Working In This Directory
- **Do not** modify `skills-lock.json` by hand — it is managed by the `omc` CLI skill installer
- The canonical architecture reference is `.agent/ARCHITECTURE.md` — read it before making structural changes
- All agent definitions live in `.agent/agents/`; all skill modules live in `.agent/skills/` and `.agents/`
- When adding new capabilities, prefer creating a skill in `.agent/skills/` over modifying existing agents

### Validation
```bash
# Quick validation during development
python .agent/scripts/checklist.py .

# Full pre-deployment verification
python .agent/scripts/verify_all.py . --url http://localhost:3000
```

### Common Patterns
- Agents are invoked by matching their `description` field to the task context
- Skills are loaded on-demand by agents via the skill loading protocol in `ARCHITECTURE.md`
- Workflows are slash commands (e.g., `/create`, `/debug`, `/plan`)

## Dependencies

### Internal
- `.agent/skills/` — skill modules consumed by agents
- `.agent/workflows/` — slash command workflow definitions
- `.agent/scripts/` — validation and verification scripts

### External
- `oh-my-claudecode` (OMC) — multi-agent orchestration layer
- Claude Code CLI — runtime environment

<!-- MANUAL: -->
