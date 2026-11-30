# Luff product requirements

Luff helps developers build better Flutter applications. Developers and AI agents should be able to create an app from a versioned profile, audit an existing app with evidence, review and apply safe migration plans, add features using consistent patterns, and verify compliance during maintenance.

The audience is Flutter teams working from terminals, CI, and ChatGPT, Codex, or Claude Code sessions with access to an execution environment. Automation must support non-interactive execution, stable exit codes and structured results. Audits should show rule IDs, severity, affected paths and remedies, and distinguish unknown results from failures.

Week 1 establishes the inherited Python CLI and the standards contract. Later weeks deliver the project operations and agent execution integrations. Acceptance includes repeatable creation, a read-only audit, a reviewed and idempotent migration, and passing format, analyze, test and available build checks. Optional capabilities require explicit selection.

Week 2 targets an early 3.0.0 PyPI release with manifest-driven creation, bundled skills, and initial project verification. Audit and migration remain separately scoped.
