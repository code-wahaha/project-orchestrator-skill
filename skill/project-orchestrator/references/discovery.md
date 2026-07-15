# Adaptive Discovery and Existing-Project Audit

## Discovery objective

Collect only the information needed to make the next material decision. Do not force every project through a fixed questionnaire.

## Question priority

Ask the unresolved question with the highest expected impact in this order:

1. Outcome and target user.
2. Primary user flow and authority model.
3. Scope boundary and acceptance criteria.
4. Data sensitivity, compliance, and destructive consequences.
5. Platform, integration, runtime, and compatibility constraints.
6. Visual direction and component constraints for UI projects.
7. Delivery, operations, and automation preferences.

Skip a question when the answer is already explicit. Restate an inferred answer and ask only if uncertainty could materially change the plan.

## Good question behavior

- Ask one question per turn in guided or assisted mode.
- Explain the consequence of the choice in one sentence.
- Prefer two or three concrete options when the decision space is bounded.
- Put the recommended option first and state the reason.
- Accept free-form answers and adapt the next question.
- Avoid asking implementation trivia before product boundaries are known.

## New-project intake

Establish:

- who has the problem;
- what they do today;
- the desired outcome;
- the primary scenario;
- what the first release must prove;
- measurable success;
- time, budget, platform, and policy limits;
- explicit non-goals.

Do not choose a framework or create pages until these answers constrain the decision.

## Existing-project audit

Before recommending changes:

1. Read local agent instructions and project specifications.
2. Inspect Git status and preserve user changes.
3. Map the relevant execution path, modules, interfaces, data, tests, and configuration.
4. Locate the closest existing feature or original implementation before inventing a new pattern.
5. Identify outdated dependencies or architecture only when they affect the requested work.
6. Classify findings as keep, repair, replace, or confirm.
7. Separate observed facts from inference.

Produce a short audit containing:

- current behavior and structure;
- reusable patterns and constraints;
- conflicts or missing rules;
- risks affecting the request;
- the smallest viable change boundary;
- decisions that require the user.

Do not refactor unrelated areas. Do not treat unfamiliar code as broken merely because another approach is possible.

## Discovery completion gate

Discovery is complete when the project has:

- an observable outcome;
- named users and a primary flow;
- bounded first-release scope;
- testable acceptance criteria;
- known high-impact constraints and risks;
- explicit unresolved decisions;
- a selected automation mode for the next phase.

If any item is missing, continue discovery or label the assumption and confidence. Do not hide uncertainty inside implementation.
