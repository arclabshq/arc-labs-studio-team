---
name: github-ship
description: Reviews a scoped change, validates it, commits intentionally, pushes a branch, and opens or updates a clear GitHub pull request. Use when the user explicitly asks to ship, publish, push, commit, or prepare repository work for review.
---

# GitHub Ship

Publish only the intended, verified change. Treat repository visibility, branch,
remote, and included files as part of the safety boundary.

## Shipping sequence

1. Confirm the repository, remote, branch, visibility, and requested end state.
2. Inspect repository status before editing or staging. Stop for unrelated or
   unclear changes that could be swept into the shipment.
3. Review the full diff and identify generated, secret, personal, or accidental
   files.
4. Run the repository's relevant checks and inspect user-visible output when
   applicable.
5. Stage only the intended files and review the staged diff.
6. Write a concise commit message that describes the outcome.
7. Push the task branch and create or update the pull request with purpose,
   examples, validation, and known limitations.
8. Read back the remote state and report the branch, commit, checks, and review
   URL.

## New public repositories

Before creating a repository, scan the entire proposed history and working tree
for private paths, credentials, personal data, internal documents, and license
gaps. Confirm the exact owner, name, and public visibility. Never make an
existing private repository public as a shortcut when a clean export is safer.

## Boundaries

Do not stage unrelated changes, bypass failed checks, force-push, merge, delete
branches, change visibility, or create a public repository unless the user has
authorized that outcome. Never place secrets in a commit or pull request, even
temporarily.
