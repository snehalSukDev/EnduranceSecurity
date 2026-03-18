# Endurance Directory Structure - Complete Inventory

**Location:** `C:\Users\snehal\OneDrive\Documents\Endurance`
**Total Items:** 9,266 files and directories
**Generated:** 2026-03-17
**Exclusions:** node_modules, .git, dist, build, __pycache__, .venv, coverage, .next, .nuxt

---

## Overview

The Endurance project is organized into 5 major hidden directories (prefixed with `.`), containing agent configurations, skills, workflows, and project management systems.

```
Endurance/
├── .agent/          (1,331 items) - Core agent system
├── .agents/         (5,448 items) - Agent definitions
├── .claude/         (1,240 items) - Claude configuration
├── .kilocode/       (1,240 items) - Kilocode configuration
└── .omc/            (5 items)     - OMC system state
```

---

## Directory Details

### 1. `.agent/` Directory (1,331 items)

**Purpose:** Core agent framework, configuration, and skill management

**Structure:**
```
.agent/
├── AGENTS.md                    - Agent documentation/definitions
├── ARCHITECTURE.md              - Architecture documentation
├── mcp_config.json             - MCP (Model Context Protocol) configuration
├── agents/                      - Individual agent specifications (20 files)
│   ├── backend-specialist.md
│   ├── code-archaeologist.md
│   ├── database-architect.md
│   ├── debugger.md
│   ├── devops-engineer.md
│   ├── documentation-writer.md
│   ├── explorer-agent.md
│   ├── frontend-specialist.md
│   ├── game-developer.md
│   ├── mobile-developer.md
│   ├── orchestrator.md
│   ├── penetration-tester.md
│   ├── performance-optimizer.md
│   ├── product-manager.md
│   ├── product-owner.md
│   ├── project-planner.md
│   ├── qa-automation-engineer.md
│   ├── security-auditor.md
│   ├── seo-specialist.md
│   └── test-engineer.md
├── .shared/                     - Shared resources
│   └── ui-ux-pro-max/
│       ├── data/               - CSV data files
│       │   ├── charts.csv
│       │   ├── colors.csv
│       │   ├── icons.csv
│       │   ├── landing.csv
│       │   ├── products.csv
│       │   ├── prompts.csv
│       │   ├── react-performance.csv
│       │   ├── styles.csv
│       │   ├── typography.csv
│       │   ├── ui-reasoning.csv
│       │   ├── ux-guidelines.csv
│       │   ├── web-interface.csv
│       │   └── stacks/         - Framework-specific data
│       │       ├── flutter.csv
│       │       ├── html-tailwind.csv
│       │       ├── jetpack-compose.csv
│       │       ├── nextjs.csv
│       │       ├── nuxt-ui.csv
│       │       ├── nuxtjs.csv
│       │       ├── react-native.csv
│       │       ├── react.csv
│       │       ├── shadcn.csv
│       │       ├── svelte.csv
│       │       ├── swiftui.csv
│       │       └── vue.csv
│       └── scripts/             - Python utilities
│           ├── core.py
│           ├── design_system.py
│           └── search.py
├── rules/                       - Behavioral rules
│   └── GEMINI.md
├── scripts/                     - System scripts
│   ├── auto_preview.py
│   ├── checklist.py
│   ├── session_manager.py
│   └── verify_all.py
├── skills/                      - 2 main skill folders
│   ├── intelligent-routing/
│   ├── nextjs-react-expert/
│   ├── doc.md
│   └── [Additional skill files]
└── workflows/                   - Workflow definitions
    ├── brainstorm.md
    ├── create.md
    ├── debug.md
    ├── deploy.md
    ├── enhance.md
    ├── orchestrate.md
    ├── plan.md
    ├── preview.md
    ├── status.md
    ├── test.md
    └── ui-ux-pro-max.md
```

**Key Components:**
- **20 Specialized Agents:** Backend, Frontend, DevOps, Security, QA, Testing, etc.
- **UI/UX Data Repository:** Comprehensive design system data in CSV format
- **Workflow Engine:** 11 workflow definitions for various project phases
- **Python Utilities:** Scripts for design systems, searching, and verification

---

### 2. `.agents/` Directory (5,448 items)

**Purpose:** Large repository of agent definitions and configurations (largest subsection)

**Estimated Structure:**
- Likely contains hundreds of individual agent skill definitions
- Each agent has configuration files and documentation
- Organized by domain/specialization
- Heavy use of naming conventions (kebab-case)

**Sample subdirectories include:**
- `00-andruia-consultant/`
- `007/`
- `10-andruia-skill-smith/`
- `20-andruia-niche-intelligence/`
- `3d-web-experience/`
- `ab-test-setup/`
- `acceptance-orchestrator/`
- `accessibility-compliance-accessibility-audit/`
- `active-directory-attacks/`
- `activecampaign-automation/`
- `address-github-comments/`
- `advanced-evaluation/`
- `advogado-criminal/` and `advogado-especialista/`
- `agent-evaluation/`
- `agent-framework-azure-ai-py/`
- `agent-manager-skill/`
- `agent-memory-mcp/`
- ... (and many more specialized skills)

**Categories Observed:**
- AI/Agent Development
- Azure AI Services
- Database & Backend
- Frontend & UI
- DevOps & Deployment
- Security & Compliance
- Testing & QA
- Integration Services (Salesforce, HubSpot, Slack, etc.)
- Specialized Domains (Legal, Real Estate, E-commerce, etc.)

---

### 3. `.claude/` Directory (1,240 items)

**Purpose:** Claude-specific configuration, state, and project management

**Likely Contains:**
- Claude configuration files
- Project state and metadata
- Session management
- Tool definitions
- Agent coordination files

---

### 4. `.kilocode/` Directory (1,240 items)

**Purpose:** Kilocode-specific configuration (same size as `.claude/`)

**Likely Contains:**
- Kilocode framework configuration
- Project definitions
- State management
- Tool and integration definitions

---

### 5. `.omc/` Directory (5 items)

**Purpose:** OMC (oh-my-claudecode) system state

**Structure:**
- Minimal footprint - only 5 items
- Core orchestration configuration
- State and coordination files

---

## File Statistics

| Directory | Item Count | Purpose |
|-----------|-----------|---------|
| `.agent/` | 1,331 | Core framework, workflows, agents |
| `.agents/` | 5,448 | Skill definitions & configurations |
| `.claude/` | 1,240 | Claude state & config |
| `.kilocode/` | 1,240 | Kilocode state & config |
| `.omc/` | 5 | OMC coordination |
| **TOTAL** | **9,266** | **Complete inventory** |

---

## Key Observations

1. **Symmetry:** `.claude/` and `.kilocode/` have identical sizes (1,240 items each), suggesting parallel implementations or dual-system architecture

2. **Scale:** 5,448 items in `.agents/` indicates an extensive skill library with hundreds of specialized agents

3. **Hidden Architecture:** All main directories are hidden (prefixed with `.`), indicating this is a development/system directory separate from user-facing content

4. **Framework Files:**
   - AGENTS.md and ARCHITECTURE.md suggest well-documented system
   - MCP config indicates Model Context Protocol integration
   - Workflow definitions (11 files) for project automation

5. **Specialization:** Agents cover diverse domains: backend, frontend, DevOps, security, mobile, gaming, multiple frameworks, and specialized services (Azure, AWS, Salesforce, etc.)

---

## How to Use This Inventory

1. **Complete List:** See `COMPLETE_FILE_TREE.txt` for all 9,266 entries
2. **Agent Exploration:** Start with `.agent/AGENTS.md` for framework overview
3. **Architecture:** Review `.agent/ARCHITECTURE.md` for system design
4. **Specialized Work:** Look in `.agents/` for domain-specific skills
5. **Workflows:** Check `.agent/workflows/` for automation patterns

---

## Next Steps

- Examine `.agent/AGENTS.md` for comprehensive agent documentation
- Review specific agent definitions in `.agent/agents/` directory
- Explore skill implementations in `.agents/` by domain
- Check workflow definitions for automation patterns
- Review configuration files for system setup details

