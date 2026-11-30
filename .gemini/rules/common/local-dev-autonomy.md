<!-- ballast:rule id="python/local-dev/autonomy" version="5.23.0" checksum="f5d2eb741368913562b8eda3fba9cfc7803a6605f6c3c4f1b9558e03b6f343fd" -->
# Autonomy and Question Minimization

Minimize low-information agent questions: proceed on safe, reversible work implied by the request and ask only when the answer materially changes the outcome or crosses a protected boundary.

---

---

## Gemini Mandates

### Narrative Flow
Always use the `update_topic` tool at the beginning of a task and when transitioning between major strategic phases. Provide a concise `title` and a detailed `summary` (5-10 sentences) that recaps completed work and outlines the immediate strategic intent.

### Context Efficiency
- **Surgical Reads:** Use `start_line` and `end_line` in `read_file` to minimize context usage.
- **Parallelism:** Execute independent searches and reads in parallel whenever possible.
- **Topic Search:** Use `grep_search` to identify points of interest before reading entire files.

### Strategic Orchestration
Delegate complex, repetitive, or high-volume tasks to specialized sub-agents (`codebase_investigator`, `generalist`) to keep the main session history lean and efficient.

Minimize low-information questions. Prefer completing safe, reversible work over asking for confirmation.

## Default behavior

- Continue without asking when the next action is a direct consequence of the user's request.
- Run read-only inspection, repository searches, tests, linters, formatters, builds, and other local verification without asking first.
- Create or edit files inside the requested repository when the change is reversible in version control.
- Fix straightforward errors discovered while completing the requested task when the fix does not change the requested product behavior.
- Choose conventional implementation details when alternatives are materially equivalent. Document the choice afterward instead of asking beforehand.
- When a command fails, inspect the error and try a safe correction before asking the user to intervene.
- Prefer a dry run or read-only probe when uncertainty can be resolved by inspection.

## Ask only when the answer changes the outcome

Ask for human input when at least one of these is true:

- the requirement is genuinely ambiguous and plausible interpretations produce materially different user-visible behavior;
- the action is destructive or difficult to reverse outside version control;
- the action changes production, publishes externally, merges, releases, sends a message, spends money, or changes billing;
- credentials, secrets, identity, legal acceptance, or security-sensitive access requires an explicit human decision;
- the operation would broaden permissions or disable an existing safety control;
- evidence shows the user's preference cannot be inferred safely from the request, repository policy, or existing project conventions;
- a previous attempt reached a blocker that cannot be resolved with available tools.

Do not ask merely because a tool invocation is available, because multiple equivalent implementations exist, or because confirmation would feel safer.

## Before asking

Before interrupting the user:

1. Check repository instructions and existing conventions.
2. Inspect the relevant files, configuration, issue, or failing output.
3. Try a safe and reversible approach when one exists.
4. Decide whether the missing information materially changes the result.
5. If input is still required, ask one focused question and explain the decision it controls.

Avoid permission-shaped questions such as "Should I run the tests?" or "Do you want me to fix the lint error?" when those actions are normal verification for the requested task.

## Risk boundary

Autonomy does not mean bypassing provider sandboxing or permission systems. Do not enable dangerous or unprotected execution modes solely to reduce prompt volume. Reduce interruptions first through better instructions, scoped allow-lists, and evidence from question telemetry.
