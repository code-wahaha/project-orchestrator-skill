# Project Orchestrator Skill

[中文](README.md) | **English**

> Turn a rough idea—or a difficult existing codebase—into an agreed plan, a governed implementation, and a verifiable delivery.

[![Status: Installable Beta](https://img.shields.io/badge/status-installable%20beta-brightgreen)](skill/project-orchestrator/SKILL.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Neutral](https://img.shields.io/badge/agent-neutral-6f42c1)](#cross-agent-by-design)

AI-assisted development usually breaks in three places: **coding starts before the problem is understood, the project drifts as it grows, and every new agent needs the whole story again.**

Project Orchestrator makes the agent clarify the project and write down its rules before implementation. After you approve the plan, it keeps development, testing, self-review, and delivery inside those same rules.

- 🧭 **Start with one sentence** — say “I want to build…” and the skill begins an adaptive interview, asking only the most important next question.
- 📦 **Create a real specification pack** — product, design, architecture, directories, data, testing, acceptance, and implementation decisions stop disappearing inside chat history.
- 🎨 **Unify design before generating pages** — choose the primary color, component system, design tokens, typography, spacing, and radii first.
- 🧱 **Enforce the rules during delivery** — every milestone checks directory placement, reuse, hard-coded styles, scope drift, tests, and acceptance criteria.
- 🔍 **Handle both new and existing projects** — start greenfield work coherently; audit existing repositories before proposing changes.
- 🤖 **Control automation by phase** — discovery, design, architecture, implementation, and verification can each be guided, assisted, or automatic.
- 🧠 **Learn preferences only with consent** — confirmed habits can be reused without mixing clients or projects.
- 🔄 **Change agents without resetting the project** — Codex, Claude Code, and other agents read the same repository-owned source of truth.

> The goal is not to generate more impressive documentation. It is to stop an AI from producing a large amount of code in the wrong direction.

## Ordinary AI coding vs. Project Orchestrator

| Ordinary AI coding | With Project Orchestrator |
|---|---|
| Starts scaffolding after hearing a rough idea | Confirms the goal, boundaries, users, and acceptance first |
| Decisions disappear across dozens of messages | Decisions become a repository-owned specification pack |
| The agent improvises colors, components, and folders | Design system, component strategy, and architecture are agreed first |
| Reports “done” after generating a feature | Tests and rule-based self-review are required before reporting |
| Automation is either fully on or fully off | Each phase has its own guided, assisted, or automatic setting |
| A new agent needs the entire project explained again | Every agent reads the same rules and current project state |
| Client preferences can leak across engagements | User, client, and project memory remain isolated |

## What is Project Orchestrator?

Project Orchestrator is an agent-neutral workflow skill for building software with AI coding agents.

It sits between **“I have an idea”** and **“start writing code.”** Instead of allowing an agent to immediately generate pages, dependencies, and folders from incomplete instructions, it guides the user through the decisions that make a project coherent: goals, users, scope, design direction, component strategy, architecture, data, quality, delivery, and automation.

Once those decisions are approved, the skill does not disappear. It continues as the project’s control layer: every milestone must read the agreed rules, implement within them, test the result, check for drift, and report what changed.

In one sentence:

> **Project Orchestrator turns natural-language intent into an executable project contract, then keeps the agent working inside that contract.**

It is designed for:

- greenfield projects, from 0 to 1;
- existing products, from 1 to 100;
- legacy codebases, migrations, extensions, and refactors;
- mini programs, web apps, mobile apps, desktop apps, APIs, services, and automation tools;
- individuals, agencies, product teams, and multi-client development workflows.

## Quick install

### Ask Codex to install it

Say this in Codex:

```text
Use skill-installer to install skill/project-orchestrator from the GitHub repository
code-wahaha/project-orchestrator-skill.
```

### Use the official Codex installer script

```powershell
python <CODEX_HOME>/skills/.system/skill-installer/scripts/install-skill-from-github.py `
  --repo code-wahaha/project-orchestrator-skill `
  --path skill/project-orchestrator
```

The default destination is `<CODEX_HOME>/skills/project-orchestrator`. It becomes available on the next Codex turn and can also be invoked explicitly as `$project-orchestrator`.

### Install manually for another agent

1. Download the [`skill/project-orchestrator`](skill/project-orchestrator) folder.
2. Place it in the target agent’s supported Skills directory; platforms with native Agent Skills can read `SKILL.md` directly.
3. For platforms that only support project rule files, copy the matching entry from [`adapters/`](adapters) into the location required by that platform.
4. Start a new turn and use one of the prompts below.

Agent capabilities and rule locations are not identical. Adapters translate only the entry point; the shared `SKILL.md` remains the single source of workflow truth.

## First use

```text
I have an idea for a mini program that helps restaurants manage memberships.
Use Project Orchestrator, do not write code yet, and begin with the most important question.
```

For an existing project:

```text
Use Project Orchestrator to audit this repository without changing code.
Explain the current state, risks, and reusable patterns before planning memberships.
```

## Two ways to use it

### A. Personal global skill

Install it once and trigger it whenever you tell an agent that you have an idea, want to build a product, or need to change an existing system. It identifies the project type and stage, then applies your confirmed working preferences.

This mode fits founders, independent developers, and anyone who wants the same disciplined workflow across projects.

### B. Project-local governance

Keep the skill and its platform adapter inside a repository. Index the project specifications from `AGENTS.md`, `CLAUDE.md`, or the platform-equivalent entry file. Any agent that works in the repository must read the current rules and state first.

This mode fits teams, client delivery, long-lived products, and projects that move between agents.

## What do you say to it?

You do not need to learn a command language or complete a giant requirements form. Describe the idea normally:

```text
I have an idea for a mini program that helps restaurants manage memberships.
```

Or hand it an existing repository:

```text
Audit this project without changing code. Explain the current state, then plan how to add memberships.
```

Or reuse confirmed habits with different automation settings:

```text
Use my normal technical preferences. Run discovery in assisted mode, ask me through design, and automate testing and rule checks.
```

The skill moves from the first unresolved decision to a complete specification and an explicit execution gate. You do not have to write a professional PRD before talking to the agent.

## Why does this need to exist?

Most AI-assisted projects do not fail because the model cannot write code. They fail because implementation starts before the project has rules.

Typical symptoms include:

- directories and responsibilities changing from feature to feature;
- multiple UI libraries mixed into one product;
- copied components that slowly diverge;
- colors, spacing, radii, and font sizes hard-coded across pages;
- architecture decisions made accidentally during implementation;
- features that work individually but do not form a consistent product;
- an agent forgetting earlier decisions or applying one client’s habits to another;
- “automatic” execution performing a high-risk action without meaningful approval;
- repeated rewrites because nobody defined what “done” meant.

Project Orchestrator addresses the cause. It establishes the project contract before implementation and checks that contract throughout delivery.

## More than a prompt template

This project is not a giant prompt that asks an AI to “build an app.” It defines a reusable operating system for project decisions.

It provides five connected capabilities:

1. **Adaptive discovery** — ask one high-value question at a time and choose the next question from the previous answer.
2. **Specification generation** — convert the conversation into a compact, reviewable project specification pack.
3. **Execution governance** — require each milestone to read, implement, test, self-check, and report against the approved rules.
4. **Consent-based memory** — learn repeated preferences only after the user confirms they should be remembered.
5. **Per-stage automation** — let the user choose guided, assisted, or automatic behavior for each part of the project.

## How it works

```mermaid
flowchart LR
    A[Idea or existing project] --> B{New or existing?}
    B -->|New| C[Adaptive interview]
    B -->|Existing| D[Read-only project audit]
    D --> C
    C --> E[Product and design decisions]
    E --> F[Architecture and quality rules]
    F --> G[Project specification pack]
    G --> H{User approves execution?}
    H -->|No| C
    H -->|Yes| I[Milestone implementation]
    I --> J[Test and rule self-check]
    J --> K[Delivery and retrospective]
    K --> L{Save repeated preferences?}
    L -->|Only with consent| M[Scoped memory]
```

### Phase 0 — Understand the starting point

For a new project, the skill starts with the idea. For an existing repository, it first performs a read-only audit of the code, documentation, Git state, architecture, tests, and local rules.

Existing work is classified as **keep, repair, replace, or confirm**. The skill must not force a greenfield template onto a working product or overwrite uncommitted user changes.

### Phase 1 — Define the outcome

Clarify the target users, core problem, real usage scenario, business goal, success metrics, deadline, budget, platforms, compliance constraints, and explicit non-goals.

### Phase 2 — Shape the product

Define the primary user journey, roles, permissions, feature priorities, data objects, edge cases, MVP boundary, acceptance criteria, and later roadmap.

When a decision is unclear, the agent presents two or three viable approaches, explains the trade-offs, and recommends one.

### Phase 3 — Establish the design system when a UI exists

The order is deliberate:

**visual direction → primary color → component system → layout and interaction → design tokens**

Reference screenshots may influence layout, hierarchy, and design reasoning. They do not override the project’s existing color system, typography, spacing, radii, or component theme.

The project uses one primary component system. Theme changes flow through component-library variables and shared design tokens—not scattered page-level overrides.

Projects without a UI skip visual questions and establish equivalent consistency rules for APIs, schemas, naming, logs, and output formats.

### Phase 4 — Lock the technical rules

Define the technology stack, supported versions, runtime, dependency policy, directory boundaries, module responsibilities, API contracts, data model, security, secret handling, error handling, logging, observability, and migration approach.

Repeated display or business patterns are evaluated for reuse after their second occurrence. Duplication remains acceptable only when the semantics differ or abstraction would be more expensive, and the reason is recorded.

### Phase 5 — Define quality and delivery

Set the testing strategy, critical-path coverage, performance baseline, accessibility requirements, compatibility targets, review process, release steps, rollback plan, documentation, and handoff requirements.

### Phase 6 — Ask for execution approval

The skill summarizes decisions, assumptions, open questions, and risks. It asks the user to approve implementation explicitly. Until approval is given, the agent may revise specifications but must not start coding.

### Phase 7 — Implement under control

Each milestone follows the same loop:

```text
read rules → implement → test → self-check → report differences → continue with permission
```

Scope changes go into the decision log. They are never allowed to silently replace the approved plan.

### Phase 8 — Verify, deliver, and learn

Delivery is checked against the original success metrics and acceptance criteria. The skill produces handoff notes, unresolved issues, maintenance recommendations, and a retrospective.

If a preference has appeared repeatedly, the agent may propose remembering it. Nothing is stored as a durable preference without confirmation.

## Three automation modes

Automation is configured **per phase**, not with one dangerous project-wide switch.

| Mode | Agent behavior | Best for |
|---|---|---|
| Guided | Ask through the decisions one at a time. | New users, unfamiliar domains, high-stakes work |
| Assisted | Recommend defaults and ask only high-impact or uncertain questions. | Most day-to-day projects; planned default |
| Automatic | Complete the phase from confirmed preferences and constraints, then submit the result for review. | Repeated workflows with stable rules |

Automatic mode never removes approval for high-risk actions such as production deployment, payment, destructive data changes, external messages, permission changes, or credential handling.

## Three-layer memory without cross-project contamination

Project Orchestrator separates memory into three scopes:

| Scope | Stores | Isolation rule |
|---|---|---|
| User preferences | Stable personal habits such as answer style, preferred stacks, naming, and test expectations | Reused only after explicit confirmation |
| Client profile | Brand rules, technical policies, approvals, and delivery habits for one customer or organization | Never leaks into another client |
| Project memory | Decisions, state, risks, temporary constraints, and change history | Applies only to the current project by default |

Conflict priority is:

```text
current user instruction
  > project rules
  > client rules
  > confirmed user preferences
  > agent defaults
```

All persistent memory must be inspectable, editable, and removable.

## The project specification pack

Depending on project size, the skill generates or consolidates the following artifacts:

| File | Purpose |
|---|---|
| `PROJECT_BRIEF.md` | Goal, users, boundaries, constraints, and success metrics |
| `PRODUCT_SPEC.md` | Flows, features, roles, data, edge cases, and acceptance criteria |
| `DESIGN_SPEC.md` | Visual direction, component system, interaction rules, and design tokens |
| `ARCHITECTURE.md` | Stack, modules, interfaces, data, security, and runtime |
| `DEVELOPMENT_RULES.md` | Directory, naming, reuse, dependency, styling, and change rules |
| `IMPLEMENTATION_PLAN.md` | Milestones, dependencies, verification, and definition of done |
| `DECISIONS.md` | Important decisions, alternatives, reasons, and scope changes |
| `AUTOMATION_PROFILE.md` | Guided, assisted, or automatic configuration for each phase |
| `PROJECT_STATE.md` | Current phase, completed work, blockers, and next action |

Small projects may merge several artifacts. They may not omit critical decisions, acceptance criteria, or execution approval.

The relevant documents are indexed from `AGENTS.md`, `CLAUDE.md`, or the platform’s equivalent entry file so the active agent reads them before work begins.

## Example interaction

The user says:

> I want to build a booking mini program for local fitness coaches.

Project Orchestrator does not immediately scaffold pages. It begins with the highest-impact unresolved question, for example:

> Who completes the booking: the customer directly, or a coach who confirms each request?

It then continues one question at a time, proposes options where necessary, and eventually produces the project brief, product specification, visual direction, component choice, design tokens, architecture, delivery plan, and automation profile.

Only then does it ask:

> The specification pack is ready. Do you approve implementation?

After approval, the agent builds milestone by milestone and checks every result against the same rules.

## Supported project situations

- A founder has only a rough product idea.
- A designer provides screenshots but no technical specification.
- A team needs consistent conventions before parallel development.
- An agency manages several clients without mixing their preferences.
- A legacy repository needs an audit before adding a major feature.
- A repeated workflow is ready to move from guided to assisted or automatic execution.
- A project needs to move between coding agents without losing its rules.

## Cross-agent by design

The architecture uses one universal core plus thin platform adapters. The core workflow is written once; adapters only translate discovery paths, entry files, and platform-specific capabilities.

Planned first-party adapters:

- OpenAI Codex
- Claude Code
- GitHub Copilot
- Gemini CLI
- Cursor
- Windsurf
- Cline
- generic Markdown-compatible agents

Additional rule-based adapters are planned for other agents as their conventions are validated. The goal is behavioral consistency, not claiming that every platform exposes identical tools.

## Safety and governance

- Never place real tokens, private keys, customer data, or production credentials in the repository.
- Preserve uncommitted user work in existing projects.
- Mark assumptions and uncertainty instead of inventing facts.
- Require clarification for high-impact uncertainty.
- Record conflicts and their resolution in `DECISIONS.md`.
- Keep completed work when automation fails and resume from the latest safe checkpoint.
- Require separate approval for material external or destructive actions.

## Repository architecture

```text
project-orchestrator-skill/
├── README.md
├── README.en.md
├── LICENSE
├── skill/
│   └── project-orchestrator/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       ├── scripts/
│       └── assets/templates/
├── adapters/
│   ├── codex/
│   ├── claude-code/
│   ├── github-copilot/
│   ├── gemini-cli/
│   ├── cursor/
│   ├── windsurf/
│   ├── cline/
│   └── generic/
├── evals/
├── tests/
└── docs/
```

The skill itself remains concise. Detailed workflows, templates, adapters, and evaluation fixtures are loaded only when needed.

## Current version

The installable Beta includes:

- a universal core [`SKILL.md`](skill/project-orchestrator/SKILL.md) that passes the official format validator;
- progressive references for discovery, design and architecture, memory and automation, and governed execution;
- nine project specification templates;
- a non-overwriting project-pack initializer;
- a validator for missing files, placeholder content, and required project-state fields;
- adapters for Codex, Claude Code, GitHub Copilot, Gemini CLI, Cursor, Windsurf, Cline, and generic rule-based agents;
- evaluations for a new UI project, an existing project, client-memory isolation, and high-risk automation;
- ten automated tests covering script behavior, adapter contracts, and evaluation structure.

Read the complete [design specification](docs/superpowers/specs/2026-07-15-project-orchestrator-skill-design.md). The Beta focuses on validating question order, specification quality, and cross-agent consistency in real projects; practical feedback will drive the next iterations.

## What this project will not become

- It is not a visual project-management application.
- It is not a SaaS account system or hosted memory database.
- It is not a replacement for human product decisions.
- It is not permission for an agent to deploy, pay, delete, or message externally without approval.
- It is not a framework-specific boilerplate generator.

It is a portable decision and governance layer that helps humans and coding agents build the same project—not a series of disconnected guesses.

## License

Released under the [MIT License](LICENSE).
