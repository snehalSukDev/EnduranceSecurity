<!-- Parent: ../AGENTS.md -->
<!-- Generated: 2026-03-17 | Updated: 2026-03-17 -->

# agents — Specialist Agent Definitions

## Purpose
Contains 20 specialist AI persona definitions. Each file defines a role-based agent with a YAML frontmatter header (`name`, `description`, `tools`, `model`, `skills`) followed by detailed behavioral instructions. Agents are invoked by the `orchestrator` or directly by users based on domain needs.

## Key Files

| File | Description |
|------|-------------|
| `orchestrator.md` | Master coordinator — decomposes tasks and routes to specialist agents |
| `project-planner.md` | Discovery, task breakdown, PLAN.md creation (must run before orchestration) |
| `frontend-specialist.md` | Web UI/UX — React, Next.js, Tailwind, components |
| `backend-specialist.md` | API, server logic, Node.js, FastAPI, database queries |
| `database-architect.md` | Schema design, SQL, Prisma ORM, migrations |
| `mobile-developer.md` | iOS, Android, React Native, Flutter, Expo |
| `game-developer.md` | Unity, Godot, Unreal, Phaser, multiplayer |
| `devops-engineer.md` | CI/CD, Docker, deployment, monitoring |
| `security-auditor.md` | Security compliance, OWASP, vulnerability audits |
| `penetration-tester.md` | Offensive security, red team, active vulnerability testing |
| `test-engineer.md` | Unit/E2E testing strategies, TDD, coverage |
| `debugger.md` | Root cause analysis, systematic debugging |
| `performance-optimizer.md` | Web Vitals, profiling, speed optimization |
| `seo-specialist.md` | SEO ranking, meta tags, Core Web Vitals, GEO |
| `documentation-writer.md` | Manuals, README, API docs (only on explicit request) |
| `product-manager.md` | Requirements, user stories, feature scoping |
| `product-owner.md` | Strategy, backlog, MVP prioritization |
| `qa-automation-engineer.md` | E2E automation, CI pipelines, regression suites |
| `code-archaeologist.md` | Legacy code analysis, refactoring, tech debt |
| `explorer-agent.md` | Codebase discovery and dependency mapping (read-only) |

## For AI Agents

### Working In This Directory
- Each agent file MUST have valid YAML frontmatter with `name`, `description`, `tools`, `model`, `skills`
- The `skills` field lists which skill modules the agent loads — these must exist in `../skills/`
- Agent boundaries are strict: each agent owns specific file types and cannot cross into other domains
- `documentation-writer` must NOT be auto-invoked — only invoke on explicit user request
- `orchestrator` enforces PLAN.md existence before routing to any specialist agents

### File Ownership Rules
| File Pattern | Owner |
|---|---|
| `**/*.test.{ts,tsx,js}`, `**/__tests__/**` | `test-engineer` |
| `**/components/**` | `frontend-specialist` |
| `**/api/**`, `**/server/**` | `backend-specialist` |
| `**/prisma/**`, `**/drizzle/**` | `database-architect` |

## Dependencies

### Internal
- `../skills/` — skill modules referenced in each agent's `skills:` frontmatter field
- `../ARCHITECTURE.md` — authoritative agent-to-skill mapping table

<!-- MANUAL: -->
