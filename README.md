# Arc Labs Studio Team

Built by [Arc Labs](https://www.arclabshq.com/?utm_source=github&utm_medium=referral&utm_campaign=studio-launch), an independent digital studio building websites, web apps, browser games and process automation.
[Explore our process automation services](https://www.arclabshq.com/services/process-automation).

A portable studio team for Claude Code, Codex, Gemini CLI, and Grok Build.

The bundle uses the open Agent Skills format: one canonical `skills/` directory,
15 focused skills, and thin manifests for each supported client. It includes
eight roles, one thinking mode, and six workflows. You can name the eight roles
without changing their stable skill IDs.

## Start here

After installation, invoke `setup-team` and use this starter prompt:

> Tell me how many roles and skills are included, then ask what I would like to
> call each new hire.

The setup skill will ask for names, show the resulting roster, and offer a
portable `.studio-team/team.yaml` configuration. It will not write that file
unless you explicitly approve the write.

## The team

| Type | Skill | What it does |
| --- | --- | --- |
| Workflow | `setup-team` | Introduces the bundle and names the roles |
| Role | `chief-of-staff` | Turns competing work into priorities, decisions, and follow-through |
| Role | `product-manager` | Frames product problems, scope, evidence, and acceptance criteria |
| Role | `tech-lead` | Grounds technical decisions in the codebase and verifies implementation |
| Role | `data-ai-lead` | Designs metrics, experiments, datasets, and AI evaluations |
| Role | `design-lead` | Improves flows and interfaces with accessible, evidence-based critique |
| Role | `content-lead` | Creates source-grounded content in a defined voice and channel |
| Role | `video-producer` | Plans scripts, shots, assets, edits, and production handoffs |
| Role | `researcher` | Produces current, cited research with facts separated from inference |
| Thinking mode | `first-principles` | Rebuilds a decision from goals, constraints, and testable assumptions |
| Workflow | `learn` | Teaches a topic through models, examples, practice, and checks |
| Workflow | `transfer` | Creates a durable handoff without leaking private context |
| Workflow | `github-ship` | Reviews, validates, commits, pushes, and opens a clear PR |
| Workflow | `swarm` | Divides a broad problem into bounded parallel or sequential tracks |
| Workflow | `dispatch-brief` | Converts evidence into a concise operating brief |

## Install

### Grok Build

```bash
grok plugin install arclabshq/arc-labs-studio-team
```

### Gemini CLI

```bash
gemini extensions install https://github.com/arclabshq/arc-labs-studio-team
```

### Claude Code

```text
/plugin marketplace add arclabshq/arc-labs-studio-team
/plugin install arc-labs-studio-team@arc-labs-studio-team
```

### Codex

```bash
codex plugin marketplace add arclabshq/arc-labs-studio-team
codex plugin add arc-labs-studio-team@arc-labs-studio-team
```

Restart the client or begin a new session after installation. See
[Compatibility](docs/COMPATIBILITY.md) for validation levels, direct skill
installation, and fallback use in other LLM clients.

## Safety and privacy

This public bundle contains no personal workspace data, transcripts, private
paths, credentials, customer records, or telemetry. The skills are
conversation-first and require explicit user intent before file writes, shell
commands, Git publishing, messages, purchases, or other external actions.

The configuration stores only the role display names you choose. The example is
generic, and the generated local configuration is ignored by Git by default.
See [Privacy and safety](docs/PRIVACY.md).

## Develop

```bash
python3 scripts/validate.py
gemini extensions validate .
grok plugin validate .
```

The repository has no runtime dependencies. Python 3 is used only for local
validation and the optional team-config helper.

## License

MIT. Adapt the roles, rename them, and use them in your own work.
