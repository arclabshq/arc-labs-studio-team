# Contributing

Contributions that make the skills clearer, safer, more portable, or easier to
validate are welcome.

Before opening a pull request:

1. Keep skill frontmatter limited to `name` and `description`.
2. Keep each `SKILL.md` below 500 lines and move deep detail to focused
   references only when needed.
3. Use model-neutral language in canonical skill bodies.
4. Do not add personal examples, private paths, secrets, transcripts, or
   invented claims.
5. Preserve stable skill IDs and treat custom names as display-only values.
6. Run `python3 scripts/validate.py`, `gemini extensions validate .`, and
   `grok plugin validate .` when those clients are available.

Describe the user problem, show a before/after example, and list the validation
you ran. By contributing, you agree that your contribution is licensed under
the MIT License.
