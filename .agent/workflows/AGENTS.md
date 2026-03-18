<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-03-17 | Updated: 2026-03-17 -->

# workflows — Slash Command Definitions

## Purpose
Contains 11 workflow files that define slash commands invokable by users (e.g., `/create`, `/debug`). Each file outlines the step-by-step procedure an agent should follow when the command is triggered, including which agents to invoke, what order to run them, and expected outputs.

## Key Files

| File | Description |
|------|-------------|
| `brainstorm.md` | `/brainstorm` — Socratic discovery questioning to clarify requirements |
| `create.md` | `/create` — Full feature creation pipeline (plan → implement → test) |
| `debug.md` | `/debug` — Root cause analysis and fix workflow |
| `deploy.md` | `/deploy` — Deployment pipeline execution |
| `enhance.md` | `/enhance` — Improve existing code quality or performance |
| `orchestrate.md` | `/orchestrate` — Explicit multi-agent coordination |
| `plan.md` | `/plan` — Task breakdown and PLAN.md generation |
| `preview.md` | `/preview` — Preview changes in browser |
| `status.md` | `/status` — Check current project health/status |
| `test.md` | `/test` — Run test suite workflow |
| `ui-ux-pro-max.md` | `/ui-ux-pro-max` — Design with 50 styles, 21 palettes, 50 fonts |

## For AI Agents

### Working In This Directory
- Workflow files define **procedures**, not agent logic — they orchestrate agents
- `/create` and `/plan` must generate or verify `PLAN.md` before spawning specialist agents
- `/orchestrate` is the explicit multi-agent entry point — use when user says "orchestrate" or needs parallel agent coordination
- Workflow files reference agents by name (e.g., `project-planner`, `frontend-specialist`)

### Common Patterns
- Most workflows follow: `explore → plan → implement → test → verify`
- Security audit is always a final step when touching auth or sensitive code
- `/brainstorm` should always precede `/create` for ambiguous requirements

## Dependencies

### Internal
- `../agents/` — all workflow files delegate to agents defined here
- `../skills/` — agents invoked by workflows load these skills

<!-- MANUAL: -->
