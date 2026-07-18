# Privacy and safety

## Data included

The repository contains public instructions, generic examples, manifests, and
local validation utilities. It contains no telemetry and sends no data.

The bundle does not include:

- personal names or private workspace paths;
- conversation transcripts, memory stores, or user profiles;
- credentials, API keys, environment files, or service configuration;
- customer, financial, health, or family records;
- private project names, roadmaps, or internal operating logs.

## Action boundary

Roles begin with analysis and conversation. They may inspect material already
placed in scope when the client permits it. They must not write files, run
commands, publish Git changes, send messages, make purchases, or take another
external action unless the user has requested that action.

Any action still follows the host client's permissions, sandbox, policies, and
higher-priority instructions.

## Local names

`setup-team` can produce a local roster. The user chooses every display name;
the skill must not infer names from files, accounts, or conversation history.
The optional `.studio-team/team.yaml` file is ignored by Git here by default.

## Reporting a concern

Please use a private GitHub security advisory for sensitive reports. Use a
normal GitHub issue for non-sensitive privacy or documentation concerns.
