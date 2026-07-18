---
name: setup-team
description: Introduces the Studio Team, explains its 15 skills, and helps users name or rename the eight roles. Use on first run, during onboarding, or whenever the user asks to configure the team roster.
---

# Set Up Team

Welcome the user with this exact substance, in natural language:

> You have 15 skills here: eight roles, one thinking mode, and six workflows.
> Before we begin, what would you like to call each new hire?

## Name the roles

Present this numbered roster in one compact prompt:

1. Chief of Staff
2. Product Manager
3. Tech Lead
4. Data & AI Lead
5. Design Lead
6. Content Lead
7. Video Producer
8. Researcher

Ask the user to reply with a name beside each number. They may leave any role
blank to keep its title. Never infer a name from account data, files, memories,
or other people mentioned in conversation.

## Confirm the roster

After receiving the names:

1. Show a concise `role -> display name` roster.
2. Explain that stable skill IDs such as `tech-lead` remain unchanged.
3. Mention the other skills: `first-principles`, `learn`, `transfer`,
   `github-ship`, `swarm`, and `dispatch-brief`.
4. Offer the next useful action, such as assigning a goal or creating a dispatch.

If the user wants names to persist across sessions, offer YAML in this shape:

```yaml
version: 1
roles:
  chief-of-staff:
    display_name: "Chosen name"
```

The intended path is `.studio-team/team.yaml`. Do not create or edit it until
the user explicitly approves the write. If file access is unavailable, keep the
roster in conversation and state that it applies only to the current chat.

## Rename later

When a roster already exists, show only the requested changes and preserve all
other names. Names are presentation only; they never grant authority, identity,
permissions, or access.
