# Design, Architecture, Quality, and Delivery

## Contents

1. UI design sequence
2. Reference-product analysis
3. Component and token policy
4. Architecture decisions
5. Data, security, and configuration
6. Quality strategy
7. Release and rollback

## UI design sequence

Do not begin with page construction. Decide the system that will make every page coherent.

1. Analyze three to five relevant products when references are available.
2. Extract layout, hierarchy, density, interaction, and brand characteristics.
3. Choose a visual direction appropriate to the product’s users and context.
4. Select a primary color and derive semantic states, surfaces, borders, and text.
5. Select one maintained component system compatible with the chosen framework version.
6. Define typography, spacing, radius, shadow, motion, grids, and responsive behavior as tokens.
7. Align project tokens with component-library theme variables.
8. Define accessibility, empty, loading, validation, error, permission, and destructive states.

## Reference-product analysis

Use screenshots and links to learn:

- information hierarchy;
- screen composition;
- navigation model;
- density and whitespace;
- interaction feedback;
- useful domain conventions.

Do not copy branding or override the project system. When reproducing a reference screen, use the project’s tokens and components first. Add a token only when the effect cannot be expressed coherently with the existing system.

## Component and token policy

- Use one primary UI component system.
- Confirm framework compatibility, maintenance status, accessibility, license, and platform coverage.
- Configure theme variables globally.
- Keep colors, type, spacing, radii, shadows, motion, breakpoints, and z-index in shared tokens.
- Prohibit page-local hard-coded design values unless a documented exception is necessary.
- Evaluate reuse when a display or business pattern appears for the second time.
- Prefer composition and variants over copied components.
- Avoid premature abstraction when semantics differ or the shared API would be more complex than the repetition.

Record the exception and rationale whenever a rule is intentionally broken.

## Architecture decisions

Choose technology after product and operational constraints are known. Prefer established project patterns for existing codebases.

Document:

- languages, frameworks, runtimes, package managers, and pinned support ranges;
- local, test, staging, and production environments;
- modules, ownership, dependency direction, and prohibited coupling;
- API, event, command, and file contracts;
- data ownership, lifecycle, migration, retention, and backup;
- third-party services, failure modes, quotas, cost, and replacement strategy;
- offline, synchronization, concurrency, idempotency, and retry requirements when relevant;
- observability and operational ownership.

State why the selected approach fits the constraints and which viable alternative was rejected.

## Data, security, and configuration

Classify data by sensitivity. Define collection, access, retention, deletion, export, and audit requirements.

Cover:

- authentication and session lifecycle;
- authorization at every trust boundary;
- input validation and output encoding;
- secrets outside source control;
- environment configuration and precedence;
- dependency and supply-chain risk;
- rate limits, abuse controls, and audit events;
- backups, recovery objectives, and migration rollback;
- privacy and jurisdiction requirements.

Never put real credentials or customer data in specifications, examples, logs, or repositories.

## Quality strategy

Scale quality work to risk, but define it before implementation.

- Unit tests: pure logic and edge cases.
- Integration tests: modules, databases, queues, files, and external boundaries.
- Contract tests: APIs, events, schemas, and compatibility.
- End-to-end tests: critical user outcomes.
- Visual tests: shared components and high-value screens.
- Accessibility tests: keyboard, focus, labels, contrast, motion, and touch targets.
- Performance tests: user-facing budgets and capacity limits.
- Security tests: authorization, validation, sensitive operations, and dependency scanning.

Tie each must-have feature to observable acceptance evidence. A generated file or successful build is not proof that the user outcome works.

## Release and rollback

Define:

- release artifact and versioning;
- migration order and backward compatibility;
- feature flags or staged rollout where useful;
- monitoring and success signals;
- rollback triggers and exact reversal steps;
- data compatibility during rollback;
- communication and ownership;
- post-release verification window.

Treat production deployment as a separate user-approved action. Preparing a release is not authorization to execute it.
