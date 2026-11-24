# Further reading

Where to go after the course. Every link was opened and checked in November 2026. Documentation pages change, so check the page itself before you rely on a detail.

## Claude Code: the controls you used

- **Configure permissions:** allow, ask and deny rules, permission modes, and what runs without asking. https://code.claude.com/docs/en/permissions
- **Hooks reference:** every hook event, matchers, exit codes, and how a hook blocks or asks. https://code.claude.com/docs/en/hooks
- **Create custom subagents:** agent files, tool lists, and how the main session hands work to a specialist. https://code.claude.com/docs/en/sub-agents

## Sharing your controls with a team

- **Settings files and precedence:** commit `.claude/settings.json` so everyone who clones the project gets the same permissions and hooks. https://code.claude.com/docs/en/settings
- **Deploy managed settings:** settings an organization deploys that no user or project file can override. https://code.claude.com/docs/en/managed-settings
- **Plugins overview:** packaging skills, agents and hooks so a team installs them as one unit. A plugin doesn't carry permission rules or a CLAUDE.md. https://code.claude.com/docs/en/plugins

## Agents and evals

- **Anthropic, "Building effective AI agents"** (Erik S. and Barry Zhang, December 19, 2024): workflows versus agents, and when to keep it simple. https://www.anthropic.com/engineering/building-effective-agents
- **Anthropic, "Demystifying evals for AI agents"** (January 9, 2026): tasks, trials, graders and harnesses, and how to read results that vary from run to run. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents

## Risks

- **Simon Willison, "The lethal trifecta for AI agents"** (June 16, 2025): private data, untrusted content and a way to send data out, and why the three together are dangerous. https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
