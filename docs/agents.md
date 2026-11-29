# Create Flutter apps with an agent

Run `luff skills` to list the files included in the installed package. Run `luff skills --dir PATH` to copy those definitions into a workspace you control.

- Codex workspace. Run `luff skills --dir .agents/skills`, then ask Codex to use `$flutter-create` for a named application with its platforms and optional capabilities.
- Claude Code workspace. Run `luff skills --dir .claude/skills`, then invoke `/flutter-create` and describe the desired Flutter application.
- ChatGPT with a compatible terminal or connected coding workspace. Install Luff and Flutter in that environment, make the skill text available to the agent, and ask it to preview a manifest before creating the app. Ordinary ChatGPT conversations do not receive shell access from the Python package.

For example, ask the agent to create an iPhone and iPad field notebook with local SQLite persistence and no cloud services. The agent should preview its manifest, create the project in an absent directory, and report the verification statuses. Ballast can distribute shared engineering guidance independently of Luff. The Luff CLI does not require Ballast.
