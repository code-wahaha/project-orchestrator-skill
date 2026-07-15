# Project Orchestrator Skill Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build, validate, publish, and locally install an agent-neutral `project-orchestrator` Skill that guides new and existing software projects from discovery through governed delivery.

**Architecture:** Keep one concise platform-neutral `SKILL.md` as the control loop. Move detailed workflows into one-level `references/`, keep generated project documents in `assets/templates/`, and provide two standard-library Python scripts for deterministic project-pack initialization and validation. Keep platform adapters thin: they point agents to the same core workflow and repository-owned project documents without duplicating orchestration logic.

**Tech Stack:** Markdown, YAML, Python 3 standard library, `unittest`, official Codex skill scaffolding and validation scripts, GitHub.

---

## File map

- `skill/project-orchestrator/SKILL.md`: trigger metadata and mandatory orchestration control loop.
- `skill/project-orchestrator/agents/openai.yaml`: Codex display metadata and default prompt.
- `skill/project-orchestrator/references/discovery.md`: adaptive interview, project classification, and specification approval gate.
- `skill/project-orchestrator/references/design-architecture.md`: UI design system, tokens, component policy, architecture, data, security, and quality decisions.
- `skill/project-orchestrator/references/memory-automation.md`: guided/assisted/automatic stage settings and three-layer consent-based memory.
- `skill/project-orchestrator/references/execution.md`: milestone loop, drift handling, verification, release, and retrospective.
- `skill/project-orchestrator/assets/templates/*.md`: project specification pack templates copied into target repositories.
- `skill/project-orchestrator/scripts/init_project_pack.py`: create a minimal or standard project pack without overwriting user files.
- `skill/project-orchestrator/scripts/validate_project_pack.py`: check required files, placeholders, UI requirements, and state fields.
- `tests/test_project_pack_scripts.py`: behavior tests for both scripts.
- `adapters/*`: platform-specific installation and entry-file snippets only.
- `evals/*.md`: realistic new-project, existing-project, memory-isolation, and high-risk-automation prompts with expected behaviors.
- `README.md` and `README.en.md`: installation, usage, status, and supported adapter documentation.

### Task 1: Initialize the standard skill package

**Files:**
- Create: `skill/project-orchestrator/SKILL.md`
- Create: `skill/project-orchestrator/agents/openai.yaml`
- Create directories: `skill/project-orchestrator/references`, `skill/project-orchestrator/scripts`, `skill/project-orchestrator/assets`

- [ ] **Step 1: Read the OpenAI interface metadata reference**

Run:

```powershell
Get-Content C:\Users\msnto\.codex\skills\.system\skill-creator\references\openai_yaml.md -Raw -Encoding utf8
```

Expected: field requirements for `display_name`, `short_description`, and `default_prompt` are available before generation.

- [ ] **Step 2: Run the official scaffolder**

Run:

```powershell
python C:\Users\msnto\.codex\skills\.system\skill-creator\scripts\init_skill.py project-orchestrator `
  --path skill `
  --resources scripts,references,assets `
  --interface "display_name=Project Orchestrator" `
  --interface "short_description=Guide software projects from idea to governed delivery" `
  --interface "default_prompt=Use $project-orchestrator to clarify this project, produce an executable specification, ask for approval, and govern implementation."
```

Expected: `skill/project-orchestrator/` exists with valid frontmatter scaffolding and `agents/openai.yaml`.

- [ ] **Step 3: Verify generated structure before customization**

Run:

```powershell
Get-ChildItem skill\project-orchestrator -Recurse | Select-Object FullName
```

Expected: `SKILL.md`, `agents/openai.yaml`, `scripts/`, `references/`, and `assets/` are present.

- [ ] **Step 4: Commit scaffolding**

```powershell
git add skill/project-orchestrator
git commit -m "chore: scaffold project orchestrator skill"
```

### Task 2: Build project-pack scripts with TDD

**Files:**
- Create: `tests/test_project_pack_scripts.py`
- Create: `skill/project-orchestrator/scripts/init_project_pack.py`
- Create: `skill/project-orchestrator/scripts/validate_project_pack.py`

- [ ] **Step 1: Write failing tests for initialization**

Create `tests/test_project_pack_scripts.py` with this harness and initialization tests:

```python
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skill" / "project-orchestrator" / "scripts"


def run_script(name: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / name), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


class ProjectPackScriptTests(unittest.TestCase):
    def test_minimal_profile_creates_only_minimal_files(self):
        expected = {
            "PROJECT_BRIEF.md",
            "DEVELOPMENT_RULES.md",
            "IMPLEMENTATION_PLAN.md",
            "DECISIONS.md",
            "PROJECT_STATE.md",
        }
        with tempfile.TemporaryDirectory() as temp:
            result = run_script("init_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual({path.name for path in Path(temp).iterdir()}, expected)

    def test_standard_ui_profile_includes_design_spec(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_script(
                "init_project_pack.py", temp, "--profile", "standard", "--ui"
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue((Path(temp) / "DESIGN_SPEC.md").is_file())
            self.assertTrue((Path(temp) / "ARCHITECTURE.md").is_file())

    def test_existing_file_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as temp:
            brief = Path(temp) / "PROJECT_BRIEF.md"
            brief.write_text("keep me", encoding="utf-8")
            result = run_script("init_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(result.returncode, 2)
            self.assertIn("PROJECT_BRIEF.md", result.stderr)
            self.assertEqual(brief.read_text(encoding="utf-8"), "keep me")
```

The test harness must invoke the scripts through `subprocess.run`, use `tempfile.TemporaryDirectory`, and assert exact created filenames and exit codes.

- [ ] **Step 2: Run initialization tests and verify RED**

Run:

```powershell
python -m unittest tests.test_project_pack_scripts -v
```

Expected: FAIL because `init_project_pack.py` does not yet exist.

- [ ] **Step 3: Implement the minimal initializer**

Implement these CLI inputs:

```text
python init_project_pack.py TARGET --profile minimal|standard [--ui]
```

Required behavior:

- Resolve templates relative to the script directory.
- Minimal profile creates `PROJECT_BRIEF.md`, `DEVELOPMENT_RULES.md`, `IMPLEMENTATION_PLAN.md`, `DECISIONS.md`, and `PROJECT_STATE.md`.
- Standard profile additionally creates `PRODUCT_SPEC.md`, `ARCHITECTURE.md`, and `AUTOMATION_PROFILE.md`.
- `--ui` additionally creates `DESIGN_SPEC.md`.
- Refuse to overwrite any existing destination file and return exit code `2` with the conflicting filenames.
- Print created filenames and return `0` on success.

- [ ] **Step 4: Run initialization tests and verify GREEN**

Run the same unittest command.

Expected: all initialization tests PASS.

- [ ] **Step 5: Write failing validation tests**

Add these validation tests to the same class:

```python
    def test_validator_reports_missing_required_files(self):
        with tempfile.TemporaryDirectory() as temp:
            result = run_script("validate_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(result.returncode, 1)
            self.assertIn("MISSING PROJECT_BRIEF.md", result.stdout)

    def test_validator_rejects_placeholder_markers(self):
        with tempfile.TemporaryDirectory() as temp:
            initialized = run_script("init_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(initialized.returncode, 0, initialized.stderr)
            brief = Path(temp) / "PROJECT_BRIEF.md"
            brief.write_text("# Brief\n\nTODO replace this\n", encoding="utf-8")
            result = run_script("validate_project_pack.py", temp, "--profile", "minimal")
            self.assertEqual(result.returncode, 1)
            self.assertIn("PLACEHOLDER PROJECT_BRIEF.md:3", result.stdout)

    def test_validator_requires_design_spec_for_ui(self):
        with tempfile.TemporaryDirectory() as temp:
            initialized = run_script("init_project_pack.py", temp, "--profile", "standard")
            self.assertEqual(initialized.returncode, 0, initialized.stderr)
            result = run_script(
                "validate_project_pack.py", temp, "--profile", "standard", "--ui"
            )
            self.assertEqual(result.returncode, 1)
            self.assertIn("MISSING DESIGN_SPEC.md", result.stdout)

    def test_validator_accepts_complete_standard_pack(self):
        with tempfile.TemporaryDirectory() as temp:
            initialized = run_script(
                "init_project_pack.py", temp, "--profile", "standard", "--ui"
            )
            self.assertEqual(initialized.returncode, 0, initialized.stderr)
            result = run_script(
                "validate_project_pack.py", temp, "--profile", "standard", "--ui"
            )
            self.assertEqual(result.returncode, 0, result.stdout)
            self.assertIn("VALID", result.stdout)
```

Assertions must cover exit codes and stable output fragments such as `MISSING`, `PLACEHOLDER`, and `VALID`.

- [ ] **Step 6: Run validation tests and verify RED**

Expected: FAIL because `validate_project_pack.py` does not yet exist.

- [ ] **Step 7: Implement the minimal validator**

Implement:

```text
python validate_project_pack.py TARGET --profile minimal|standard [--ui]
```

Required behavior:

- Use the same profile file sets as the initializer.
- Report each missing file as `MISSING <name>`.
- Scan project-pack Markdown for `TBD`, `TODO`, `待定`, and `待补充`; report `PLACEHOLDER <name>:<line>`.
- Require `Current Phase`, `Execution Approved`, and `Next Action` fields in `PROJECT_STATE.md`.
- Return `1` for validation failure and `0` with `VALID <target>` on success.

- [ ] **Step 8: Run all script tests and verify GREEN**

Run:

```powershell
python -m unittest discover -s tests -v
```

Expected: all tests PASS with no warnings.

- [ ] **Step 9: Commit scripts and tests**

```powershell
git add tests skill/project-orchestrator/scripts
git commit -m "feat: add deterministic project pack tooling"
```

### Task 3: Add project specification templates

**Files:**
- Create: `skill/project-orchestrator/assets/templates/PROJECT_BRIEF.md`
- Create: `skill/project-orchestrator/assets/templates/PRODUCT_SPEC.md`
- Create: `skill/project-orchestrator/assets/templates/DESIGN_SPEC.md`
- Create: `skill/project-orchestrator/assets/templates/ARCHITECTURE.md`
- Create: `skill/project-orchestrator/assets/templates/DEVELOPMENT_RULES.md`
- Create: `skill/project-orchestrator/assets/templates/IMPLEMENTATION_PLAN.md`
- Create: `skill/project-orchestrator/assets/templates/DECISIONS.md`
- Create: `skill/project-orchestrator/assets/templates/AUTOMATION_PROFILE.md`
- Create: `skill/project-orchestrator/assets/templates/PROJECT_STATE.md`

- [ ] **Step 1: Write templates with explicit fields**

Use `<!-- replace: project-specific value -->` instructional comments instead of validator-blocked placeholder markers. Required sections:

- `PROJECT_BRIEF.md`: Problem, Users, Outcome, Success Metrics, Constraints, Non-goals, Assumptions.
- `PRODUCT_SPEC.md`: Roles, Primary Flow, Features, Data Objects, Edge Cases, Acceptance Criteria, Later Scope.
- `DESIGN_SPEC.md`: Visual Direction, Primary Palette, Component System, Tokens, Layout, Interaction, Accessibility.
- `ARCHITECTURE.md`: Stack, Runtime, Modules, Interfaces, Data, Security, Configuration, Errors, Observability, Migration.
- `DEVELOPMENT_RULES.md`: Directory Map, Naming, Reuse, Dependencies, Styling, Testing, Change Control, Self-check.
- `IMPLEMENTATION_PLAN.md`: Milestones, Dependencies, Verification, Definition of Done, Release and Rollback.
- `DECISIONS.md`: dated decision table with choice, alternatives, reason, impact, and owner.
- `AUTOMATION_PROFILE.md`: phase table with mode, allowed actions, approval gates, and fallback.
- `PROJECT_STATE.md`: exact fields `Current Phase`, `Execution Approved`, and `Next Action`, plus completed work, blockers, and risks.

- [ ] **Step 2: Run initializer and validator against temporary minimal and standard packs**

Run both profiles in temporary directories and validate their generated structure.

Expected: both profiles return `VALID`; standard UI includes `DESIGN_SPEC.md`.

- [ ] **Step 3: Commit templates**

```powershell
git add skill/project-orchestrator/assets/templates
git commit -m "feat: add project specification templates"
```

### Task 4: Author the core workflow and progressive references

**Files:**
- Modify: `skill/project-orchestrator/SKILL.md`
- Create: `skill/project-orchestrator/references/discovery.md`
- Create: `skill/project-orchestrator/references/design-architecture.md`
- Create: `skill/project-orchestrator/references/memory-automation.md`
- Create: `skill/project-orchestrator/references/execution.md`
- Modify: `skill/project-orchestrator/agents/openai.yaml`

- [ ] **Step 1: Write `SKILL.md` trigger metadata**

Use only `name` and `description` frontmatter. The description must trigger on creating, extending, migrating, refactoring, or taking over any software project, including mini programs, web, mobile, desktop, APIs, services, and automation, for both 0-to-1 and 1-to-100 work.

- [ ] **Step 2: Write the mandatory control loop**

Keep the body under 500 lines and use imperative language. Require:

1. Classify new versus existing project.
2. Read local rules and audit existing work before asking design questions.
3. Ask one question at a time; use assisted mode by default.
4. Generate only the project-pack files appropriate to project scale.
5. Present assumptions, risks, and unresolved decisions.
6. Obtain explicit execution approval before implementation.
7. Run each milestone through read, implement, test, self-check, and report.
8. Ask before saving preferences and before high-risk external actions.

Route detailed stages to the four reference files and deterministic operations to the scripts.

- [ ] **Step 3: Write one-level reference documents**

Each reference over 100 lines must begin with a table of contents. Avoid repeating the mandatory control loop. Cover:

- adaptive discovery and existing-project audit;
- design tokens, one-component-system policy, architecture, security, quality, and delivery;
- per-stage modes, automation authorization, user/client/project memory isolation, conflict precedence, and deletion;
- milestone governance, drift logging, verification, release, rollback, handoff, and retrospective.

- [ ] **Step 4: Regenerate and inspect `agents/openai.yaml`**

Run `generate_openai_yaml.py` with the final display name, short description, and `$project-orchestrator` default prompt. Do not add icons or brand colors.

- [ ] **Step 5: Run official skill validation**

```powershell
python C:\Users\msnto\.codex\skills\.system\skill-creator\scripts\quick_validate.py skill\project-orchestrator
```

Expected: validation success.

- [ ] **Step 6: Commit core skill**

```powershell
git add skill/project-orchestrator
git commit -m "feat: add project orchestration workflow"
```

### Task 5: Add thin platform adapters

**Files:**
- Create: `adapters/codex/AGENTS.snippet.md`
- Create: `adapters/claude-code/CLAUDE.snippet.md`
- Create: `adapters/github-copilot/copilot-instructions.md`
- Create: `adapters/gemini-cli/GEMINI.snippet.md`
- Create: `adapters/cursor/project-orchestrator.mdc`
- Create: `adapters/windsurf/project-orchestrator.md`
- Create: `adapters/cline/project-orchestrator.md`
- Create: `adapters/generic/AGENT_RULES.md`

- [ ] **Step 1: Write adapter contract**

Every adapter must instruct the platform to:

- activate or read `project-orchestrator` for project creation, extension, migration, refactor, or takeover;
- read `PROJECT_STATE.md`, `DEVELOPMENT_RULES.md`, and other indexed specifications before implementation;
- refuse to implement before `Execution Approved` is affirmative;
- run the milestone self-check and update decisions/state;
- preserve platform-specific syntax without copying the core workflow.

- [ ] **Step 2: Verify adapter links and duplication**

Run a link checker and confirm no adapter reproduces more than the short contract above.

Expected: all relative links resolve and core orchestration remains in one place.

- [ ] **Step 3: Commit adapters**

```powershell
git add adapters
git commit -m "feat: add cross-agent adapters"
```

### Task 6: Add behavioral evaluations

**Files:**
- Create: `evals/new-ui-project.md`
- Create: `evals/existing-project.md`
- Create: `evals/memory-isolation.md`
- Create: `evals/high-risk-automation.md`

- [ ] **Step 1: Write raw user prompts and observable expectations**

Each evaluation must contain only a realistic user prompt, setup facts, and behavior checks. Required checks include one-question-at-a-time discovery, audit-before-change, no cross-client memory leakage, and separate approval for production/destructive actions.

- [ ] **Step 2: Add static evaluation checks to unittest**

Add tests that assert every evaluation contains `User prompt`, `Setup`, and `Expected behaviors`, and that no file contains answer leakage such as an intended generated specification.

- [ ] **Step 3: Run full tests and official validation**

Expected: all unittests pass and `quick_validate.py` succeeds.

- [ ] **Step 4: Commit evaluations**

```powershell
git add evals tests
git commit -m "test: add project orchestrator evaluations"
```

### Task 7: Publish accurate installation and usage documentation

**Files:**
- Modify: `README.md`
- Modify: `README.en.md`

- [ ] **Step 1: Replace design-only status with released functionality**

Document the exact files now available and avoid future-tense claims for implemented features.

- [ ] **Step 2: Add verified install commands**

Document installation through the official installer script from:

```text
repo: code-wahaha/project-orchestrator-skill
path: skill/project-orchestrator
```

Also document manual platform adapter use without claiming identical native Skill support where it has not been verified.

- [ ] **Step 3: Add a first-use example**

Use the command-independent prompt:

```text
我有个想法，想做一个帮助餐饮店管理会员的小程序。请使用项目总控流程，先别写代码。
```

Mirror the example in English.

- [ ] **Step 4: Run link, encoding, placeholder, and diff checks**

Expected: zero missing local links, UTF-8 without replacement characters, zero blocked placeholders, and clean `git diff --check`.

- [ ] **Step 5: Commit documentation**

```powershell
git add README.md README.en.md
git commit -m "docs: add installation and first-use guide"
```

### Task 8: Validate, publish, install, and smoke test

**Files:**
- Install destination: `C:\Users\msnto\.codex\skills\project-orchestrator`

- [ ] **Step 1: Run the full local verification suite**

```powershell
python -m unittest discover -s tests -v
python C:\Users\msnto\.codex\skills\.system\skill-creator\scripts\quick_validate.py skill\project-orchestrator
git diff --check
git status --short --branch
```

Expected: all tests pass, skill validation succeeds, diff check is clean, and only intentional committed changes exist.

- [ ] **Step 2: Push the repository**

Use GitHub CLI credentials for the HTTPS remote to avoid the Windows credential-helper selector.

Expected: local `HEAD`, `origin/main`, and GitHub remote `main` have the same commit SHA.

- [ ] **Step 3: Install with the official installer**

```powershell
python C:\Users\msnto\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py `
  --repo code-wahaha/project-orchestrator-skill `
  --path skill/project-orchestrator
```

Expected: `C:\Users\msnto\.codex\skills\project-orchestrator\SKILL.md` exists and the installer reports success.

- [ ] **Step 4: Validate the installed copy independently**

Run `quick_validate.py` against the installed directory and compare the installed `SKILL.md` hash with the repository copy.

Expected: validation succeeds and hashes match.

- [ ] **Step 5: Smoke-test discovery metadata**

Read the installed frontmatter and confirm the description covers new projects, existing projects, major extensions, migrations, and refactors across UI and non-UI software.

- [ ] **Step 6: Report activation timing**

State that the newly installed Skill becomes discoverable on the user’s next Codex turn, as required by the installer workflow.
