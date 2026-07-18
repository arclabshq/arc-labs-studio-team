# Compatibility

The canonical source is the open Agent Skills layout under `skills/`. Every
skill has portable YAML frontmatter with only `name` and `description`, plus
plain Markdown instructions. Vendor-specific metadata lives outside the skill
body so behavior does not fork by model.

| Client | Native packaging | Skill loading | Local validation |
| --- | --- | --- | --- |
| Claude Code | `.claude-plugin/plugin.json` and marketplace | Native `skills/` discovery | `claude plugin validate .` |
| Codex | `.codex-plugin/plugin.json` and repo marketplace | Native plugin skills | Plugin and skill validators |
| Gemini CLI | `gemini-extension.json` | Native extension skills | `gemini extensions validate .` |
| Grok Build | Claude-compatible plugin | Native plugin skills | `grok plugin validate .` |

## What compatibility means

- The same 15 `SKILL.md` files are installed for all four clients.
- Stable IDs such as `tech-lead` do not change when a user assigns a display
  name.
- Skills do not assume a vendor-specific tool name. They describe the required
  action and defer to the tools and permission model available in the client.
- A client without multi-agent execution can run `swarm` as sequential expert
  lenses and still produce the same merged deliverable.
- A client without plugin installation can use an individual `SKILL.md` as
  supplied instructions. That is prompt compatibility, not native installation.

## First-run naming

No cross-vendor standard currently guarantees that an extension can interrupt a
new session automatically. The portable first-run surface is the `setup-team`
skill plus the starter prompt in the plugin metadata and README. It introduces
the counts, asks the user to name eight roles, and offers a local configuration.

This avoids install hooks, hidden writes, or a different naming system for each
vendor.

## Official formats

- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Code plugin reference](https://code.claude.com/docs/en/plugins-reference)
- [Codex plugins](https://learn.chatgpt.com/docs/plugins)
- [Gemini CLI extension reference](https://geminicli.com/docs/extensions/reference/)
- [Grok Build skills and plugins](https://docs.x.ai/build/features/skills-plugins-marketplaces)
