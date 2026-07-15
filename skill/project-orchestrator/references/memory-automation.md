# Scoped Memory and Per-Phase Automation

## Automation modes

Configure every phase independently:

- **Guided**: ask each material decision one at a time.
- **Assisted**: infer low-risk defaults, state recommendations, and ask high-impact questions.
- **Automatic**: complete the phase from confirmed constraints and submit a decision summary.

Use assisted mode when no preference is recorded. Fall back from automatic to assisted or guided when:

- evidence conflicts;
- a required preference is missing;
- the decision affects production, money, destructive data, external communication, permissions, credentials, compliance, or a material scope change;
- confidence is too low to recover cheaply.

Record phase, mode, allowed actions, approval gates, and failure fallback in `AUTOMATION_PROFILE.md`.

## Memory scopes

### User preference

Store a stable working preference reusable across the user’s projects, such as communication style, common technology preferences, naming, testing expectations, or approval cadence.

### Client profile

Store one client or organization’s brand, technical policy, approval process, compliance constraints, and delivery requirements. Keep each client isolated.

### Project memory

Store the current project’s decisions, state, risks, temporary constraints, and change history. Keep it local to the project by default.

## Consent protocol

Never silently convert observed behavior into durable memory.

When a pattern repeats:

1. State the proposed memory exactly.
2. State its scope: user, client, or project.
3. Explain where it will apply and where it will not.
4. Ask for confirmation.
5. Save only after an affirmative response.
6. Provide a way to inspect, change, or delete it.

Do not store secrets, private customer data, transient moods, or unverified inferences as preferences.

## Conflict handling

Resolve conflicts in this order:

```text
current user instruction
  > project rules
  > client rules
  > confirmed user preferences
  > agent defaults
```

Surface a conflict when the lower-level rule would materially affect the result. Record the accepted resolution in `DECISIONS.md` when it changes the project contract.

## Client isolation check

Before applying client memory, verify the active client identity from project context. If identity is absent or ambiguous, do not apply client-specific rules. Ask one clarifying question or proceed only with project-local and user-global rules.
