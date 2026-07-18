# Team configuration

Role names are optional display names. Invocation IDs remain stable so prompts,
links, and automation continue to work.

## Location

Use `.studio-team/team.yaml` in the workspace where you want the names to apply.
The path is ignored by Git in this repository because names may be personal. A
team can deliberately commit its own configuration if everyone agrees.

Copy `TEAM.example.yaml`, edit the eight `display_name` values, or run:

```bash
mkdir -p .studio-team
python3 scripts/setup_team.py > .studio-team/team.yaml
```

The script prints prompts to the terminal and YAML to standard output. It does
not create directories or write files on its own.

## Resolution rules

When a role starts:

1. Look for `.studio-team/team.yaml` in the current workspace.
2. Use the `display_name` under the matching stable role ID.
3. If the file or value is absent, use the role title.
4. Treat the custom name as presentation only. It does not grant authority,
   permissions, identity, or access.

If a client cannot read workspace files, keep the roster in the conversation.
