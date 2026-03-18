# Endurance Project - Quick Reference Guide

## Summary

- **Total Files & Directories:** 9,266
- **Root Location:** `C:\Users\snehal\OneDrive\Documents\Endurance`
- **Architecture Type:** Multi-agent framework with skill-based system
- **Main Components:** 5 hidden directories (`.agent`, `.agents`, `.claude`, `.kilocode`, `.omc`)

---

## Directory Map

```
Endurance/
├── .agent/                  1,331 items
│   ├── AGENTS.md           - Start here for agent overview
│   ├── ARCHITECTURE.md      - System design documentation
│   ├── agents/             - 20 core agent definitions
│   ├── workflows/          - 11 workflow automation files
│   ├── skills/             - Intelligent routing & Next.js expertise
│   ├── .shared/ui-ux-pro-max/ - Design system data & scripts
│   ├── scripts/            - Python utilities (preview, verify, session mgmt)
│   ├── rules/              - GEMINI behavioral rules
│   ├── mcp_config.json     - Model Context Protocol config
│   └── workflows/          - brainstorm, create, debug, deploy, etc.
│
├── .agents/                 5,448 items
│   └── [Hundreds of skill definitions organized by domain]
│       ├── Agent development skills
│       ├── Azure AI services
│       ├── Framework expertise (React, Next.js, Vue, Angular, etc.)
│       ├── Integration services (Salesforce, HubSpot, Slack, etc.)
│       ├── DevOps & deployment
│       ├── Security & compliance
│       └── Specialized domains (legal, real estate, e-commerce, etc.)
│
├── .claude/                 1,240 items
│   └── Claude framework state & configuration
│
├── .kilocode/               1,240 items
│   └── Kilocode framework state & configuration
│
└── .omc/                    5 items
    └── OMC (oh-my-claudecode) orchestration state
```

---

## Core Agents (20 Total)

Located in `.agent/agents/`:

1. **backend-specialist.md** - Backend development expertise
2. **code-archaeologist.md** - Code analysis & history
3. **database-architect.md** - Database design & optimization
4. **debugger.md** - Issue diagnosis & troubleshooting
5. **devops-engineer.md** - Infrastructure & deployment
6. **documentation-writer.md** - Technical documentation
7. **explorer-agent.md** - Codebase exploration
8. **frontend-specialist.md** - Frontend development
9. **game-developer.md** - Game development expertise
10. **mobile-developer.md** - Mobile app development
11. **orchestrator.md** - Agent coordination
12. **penetration-tester.md** - Security testing
13. **performance-optimizer.md** - Performance tuning
14. **product-manager.md** - Product strategy
15. **product-owner.md** - Product ownership
16. **project-planner.md** - Project management
17. **qa-automation-engineer.md** - QA automation
18. **security-auditor.md** - Security auditing
19. **seo-specialist.md** - SEO optimization
20. **test-engineer.md** - Testing strategies

---

## Workflows (11 Total)

Located in `.agent/workflows/`:

- **brainstorm.md** - Ideation & planning
- **create.md** - Project creation
- **debug.md** - Debugging workflow
- **deploy.md** - Deployment process
- **enhance.md** - Feature enhancement
- **orchestrate.md** - Agent orchestration
- **plan.md** - Strategic planning
- **preview.md** - Preview generation
- **status.md** - Status reporting
- **test.md** - Testing workflow
- **ui-ux-pro-max.md** - UI/UX optimization

---

## Key Files to Review First

### 1. Framework Documentation
- `.agent/AGENTS.md` - Complete agent catalog & descriptions
- `.agent/ARCHITECTURE.md` - System architecture & design

### 2. Configuration
- `.agent/mcp_config.json` - Model Context Protocol setup
- `.agent/rules/GEMINI.md` - Behavioral rules

### 3. Utilities
- `.agent/scripts/auto_preview.py` - Auto-preview functionality
- `.agent/scripts/verify_all.py` - Verification script
- `.agent/scripts/session_manager.py` - Session management
- `.agent/scripts/checklist.py` - Checklist generation

### 4. Design System
- `.agent/.shared/ui-ux-pro-max/data/` - CSV data files for design
  - colors.csv, typography.csv, icons.csv
  - charts.csv, react-performance.csv
  - Framework stacks: React, Vue, Angular, Next.js, Nuxt, etc.

---

## Specialization by Category

### Development Frameworks
- React, Next.js, Vue, Angular, Svelte, Nuxt
- Flutter, React Native, Jetpack Compose
- HTML + Tailwind, shadcn/ui
- SwiftUI

### Cloud & Services
- Azure AI (multiple services)
- AWS (serverless, cost optimization)
- Google Cloud
- Database systems

### Integration Services
- Salesforce, HubSpot
- Slack, Microsoft Teams
- Zapier, ActiveCampaign
- Airtable, Notion
- Analytics (Amplitude, Mixpanel, Segment)

### Specializations
- Security & penetration testing
- Performance optimization
- SEO & marketing
- DevOps & infrastructure
- Game development
- Mobile development
- Real estate, e-commerce, legal, etc.

---

## Statistics

| Category | Count | Notes |
|----------|-------|-------|
| Total Entries | 9,266 | Files + directories |
| Core Agents | 20 | Specialized agent types |
| Skills | 5,448+ | Domain-specific implementations |
| Workflows | 11 | Automation processes |
| CSV Data Files | 19 | Design system data |
| Python Scripts | 4 | System utilities |
| Config Files | 1 | MCP configuration |

---

## Generated Documentation Files

Two additional files have been created in the Endurance directory:

1. **COMPLETE_FILE_TREE.txt** - All 9,266 entries, sorted alphabetically
2. **DIRECTORY_STRUCTURE_SUMMARY.md** - Detailed breakdown with examples

---

## How to Navigate

### For New Users
1. Start with `.agent/AGENTS.md`
2. Review `.agent/ARCHITECTURE.md`
3. Explore specific agent files in `.agent/agents/`
4. Check workflows in `.agent/workflows/`

### For Domain Specialists
1. Search `.agents/` for your specialization
2. Look for framework-specific skills (e.g., "nextjs", "react", "azure")
3. Review related configuration in `.claude/` or `.kilocode/`

### For System Configuration
1. Review `.agent/mcp_config.json`
2. Check `.agent/rules/GEMINI.md` for behavioral rules
3. Examine scripts in `.agent/scripts/`

### For Design & UI Work
1. Explore `.agent/.shared/ui-ux-pro-max/data/`
2. Review design system CSVs
3. Check framework-specific guidelines

---

## Key Insights

1. **Dual System Architecture:** `.claude/` and `.kilocode/` have identical sizes (1,240 items), suggesting parallel implementations

2. **Extensive Skill Library:** 5,448+ items in `.agents/` indicates hundreds of specialized skills

3. **Well-Documented:** AGENTS.md and ARCHITECTURE.md provide framework documentation

4. **Automation-Ready:** 11 pre-defined workflows for common project phases

5. **Design System Included:** Comprehensive UI/UX data in CSV format with multiple framework stacks

6. **Modular Agent System:** 20 core agents handle different specializations; can be combined for complex tasks

---

## File Locations Summary

```
.agent/AGENTS.md              → Agent documentation
.agent/ARCHITECTURE.md         → System design
.agent/agents/*.md             → Individual agent specs
.agent/workflows/*.md          → Workflow definitions
.agent/scripts/*.py            → System utilities
.agent/.shared/ui-ux-pro-max/  → Design system data
.agent/mcp_config.json         → Protocol configuration
.agents/                       → Skill implementations
.claude/                       → Claude configuration
.kilocode/                     → Kilocode configuration
.omc/                          → Orchestration state
```

---

**Last Updated:** 2026-03-17
**Total Size Coverage:** 9,266 items across 5 main directories
**Status:** Complete inventory available

