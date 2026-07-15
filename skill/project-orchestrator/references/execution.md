# Governed Execution, Verification, and Handoff

## Before a milestone

1. Confirm `Execution Approved: yes`.
2. Read the current state, development rules, relevant specifications, decisions, and milestone plan.
3. Inspect the affected implementation and tests.
4. Restate the milestone outcome, boundaries, and verification evidence.
5. Stop if the plan conflicts with the repository or authority.

## During a milestone

- Make the smallest coherent change that produces the approved outcome.
- Follow existing patterns unless the contract explicitly replaces them.
- Use tests before implementation for new behavior and bug fixes when the environment supports it.
- Preserve unrelated and uncommitted user changes.
- Keep secrets and sensitive data out of code, commands, fixtures, and logs.
- Record a material design, scope, architecture, or operational deviation before continuing.

## Verification

Run the strongest relevant evidence available:

- behavior tests for the changed outcome;
- unit, integration, contract, end-to-end, visual, accessibility, performance, or security checks required by the contract;
- format, lint, type, build, packaging, and configuration validation;
- comparison with the known-good or original implementation in existing projects.

Read the actual output. Do not report success based on expectation or stale evidence.

## Rule self-check

Compare the result with `DEVELOPMENT_RULES.md`, `DESIGN_SPEC.md`, `ARCHITECTURE.md`, and acceptance criteria. Check file placement, naming, reuse, dependencies, tokens, errors, security, tests, and scope.

Fix implementation drift before reporting. If the approved rule is no longer correct, stop and request a contract change.

## State update

After verified work:

- add completed evidence to `PROJECT_STATE.md`;
- set the next action and current phase;
- add accepted deviations to `DECISIONS.md`;
- update the plan only when sequencing or scope changed;
- retain failed checks and blockers instead of hiding them.

## Milestone report

Lead with the outcome, then report:

- what changed;
- how it was verified, including fresh commands or observable evidence;
- how it passed the project-rule self-check;
- assumptions and trade-offs;
- blockers, remaining risks, and the next action.

## Release

Prepare release artifacts, migrations, monitoring, rollback steps, and post-release checks. Ask separately before executing production, publishing, messaging, payment, permission, or destructive actions.

After release, verify the real environment against the success signals and rollback triggers. Do not treat a successful command as proof of healthy user behavior.

## Handoff and retrospective

Produce:

- delivered outcomes and acceptance evidence;
- deployed or packaged versions;
- known limitations and unresolved issues;
- operational ownership and maintenance instructions;
- rollback and recovery readiness;
- decisions worth retaining;
- proposed preference memories, each requiring confirmation.

Close the project only when the agreed success criteria are met or the user explicitly accepts the documented gap.
