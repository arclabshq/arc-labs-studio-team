#!/usr/bin/env python3
"""Validate structure, metadata, portability, and public-safety invariants."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {"", ".json", ".md", ".py", ".toml", ".txt", ".yaml", ".yml"}
EXPECTED_COUNTS = {"roles": 8, "thinking_modes": 1, "workflows": 6, "total": 15}
EXPECTED_VERSION = "0.1.0"

# Split sensitive literals so the scanner can inspect its own source safely.
FORBIDDEN_LITERALS = (
    "a" + "lex",
    "c" + "rystal",
    "r" + "eeder",
    "arc-labs-" + "brain",
    "/Us" + "ers/",
    "My" + " Drive",
)

EMAIL_PATTERN = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
SECRET_PATTERN = re.compile(
    r"(?i)(api[_-]?key|access[_-]?token|password|secret)\s*[:=]\s*[\"']?[A-Za-z0-9_./+-]{12,}"
)
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class ValidationError(Exception):
    pass


def fail(message: str) -> None:
    raise ValidationError(message)


def load_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"Invalid JSON at {path.relative_to(ROOT)}: {error}")


def parse_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        fail(f"Missing YAML frontmatter: {path.relative_to(ROOT)}")
    try:
        frontmatter, body = text[4:].split("\n---\n", 1)
    except ValueError:
        fail(f"Unclosed YAML frontmatter: {path.relative_to(ROOT)}")

    fields: dict[str, str] = {}
    for line in frontmatter.splitlines():
        if ":" not in line:
            fail(f"Invalid frontmatter line in {path.relative_to(ROOT)}: {line}")
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()
    return fields, body


def validate_catalog() -> list[dict[str, str]]:
    catalog = load_json(ROOT / "catalog.json")
    if not isinstance(catalog, dict):
        fail("catalog.json must contain an object")
    if catalog.get("counts") != EXPECTED_COUNTS:
        fail(f"Catalog counts must be {EXPECTED_COUNTS}")
    skills = catalog.get("skills")
    if not isinstance(skills, list) or len(skills) != EXPECTED_COUNTS["total"]:
        fail("Catalog must list exactly 15 skills")

    ids = [item.get("id") for item in skills if isinstance(item, dict)]
    if len(ids) != len(set(ids)):
        fail("Catalog skill IDs must be unique")
    if any(not isinstance(skill_id, str) or not NAME_PATTERN.fullmatch(skill_id) for skill_id in ids):
        fail("Catalog contains an invalid skill ID")

    actual_counts = {
        "roles": sum(item.get("type") == "role" for item in skills),
        "thinking_modes": sum(item.get("type") == "thinking_mode" for item in skills),
        "workflows": sum(item.get("type") == "workflow" for item in skills),
        "total": len(skills),
    }
    if actual_counts != EXPECTED_COUNTS:
        fail(f"Catalog type totals do not match counts: {actual_counts}")
    return skills


def validate_skills(catalog_skills: list[dict[str, str]]) -> None:
    expected_ids = {item["id"] for item in catalog_skills}
    skill_paths = sorted((ROOT / "skills").glob("*/SKILL.md"))
    actual_ids = {path.parent.name for path in skill_paths}
    if actual_ids != expected_ids:
        missing = sorted(expected_ids - actual_ids)
        extra = sorted(actual_ids - expected_ids)
        fail(f"Skill directories differ from catalog; missing={missing}, extra={extra}")

    for path in skill_paths:
        fields, body = parse_frontmatter(path)
        relative = path.relative_to(ROOT)
        if set(fields) != {"name", "description"}:
            fail(f"Frontmatter must contain only name and description: {relative}")
        if fields["name"] != path.parent.name:
            fail(f"Skill name must match its directory: {relative}")
        if not fields["description"] or len(fields["description"]) > 1024:
            fail(f"Skill description length is invalid: {relative}")
        if "when" not in fields["description"].lower() and "use" not in fields["description"].lower():
            fail(f"Skill description must say when to use it: {relative}")
        if not body.strip():
            fail(f"Skill body is empty: {relative}")
        if len(path.read_text(encoding="utf-8").splitlines()) >= 500:
            fail(f"Skill exceeds the 500-line limit: {relative}")

        openai_path = path.parent / "agents" / "openai.yaml"
        if not openai_path.is_file():
            fail(f"Missing OpenAI interface metadata: {openai_path.relative_to(ROOT)}")
        openai_text = openai_path.read_text(encoding="utf-8")
        required_fragments = (
            "interface:",
            "display_name:",
            "short_description:",
            "default_prompt:",
            "policy:",
            "allow_implicit_invocation:",
            f"${fields['name']}",
        )
        for fragment in required_fragments:
            if fragment not in openai_text:
                fail(f"Missing '{fragment}' in {openai_path.relative_to(ROOT)}")


def validate_manifests() -> None:
    codex = load_json(ROOT / ".codex-plugin" / "plugin.json")
    claude = load_json(ROOT / ".claude-plugin" / "plugin.json")
    gemini = load_json(ROOT / "gemini-extension.json")
    codex_marketplace = load_json(ROOT / ".agents" / "plugins" / "marketplace.json")
    claude_marketplace = load_json(ROOT / ".claude-plugin" / "marketplace.json")

    for label, manifest in (("Codex", codex), ("Claude", claude), ("Gemini", gemini)):
        if not isinstance(manifest, dict):
            fail(f"{label} manifest must contain an object")
        if manifest.get("name") != "arc-labs-studio-team":
            fail(f"{label} manifest has the wrong name")
        if manifest.get("version") != EXPECTED_VERSION:
            fail(f"{label} manifest version must be {EXPECTED_VERSION}")

    if not isinstance(codex_marketplace, dict) or not codex_marketplace.get("plugins"):
        fail("Codex marketplace must list the plugin")
    if not isinstance(claude_marketplace, dict) or not claude_marketplace.get("plugins"):
        fail("Claude marketplace must list the plugin")


def validate_team_example(catalog_skills: list[dict[str, str]]) -> None:
    role_ids = [item["id"] for item in catalog_skills if item["type"] == "role"]
    example = (ROOT / "TEAM.example.yaml").read_text(encoding="utf-8")
    for role_id in role_ids:
        if f"  {role_id}:" not in example:
            fail(f"TEAM.example.yaml is missing {role_id}")


def iter_public_text() -> list[Path]:
    paths: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() in TEXT_SUFFIXES:
            paths.append(path)
    return paths


def validate_public_surface() -> None:
    unresolved_marker = "to" + "do"
    for path in iter_public_text():
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        for literal in FORBIDDEN_LITERALS:
            if literal.lower() in lowered:
                fail(f"Forbidden private literal found in {path.relative_to(ROOT)}")
        if EMAIL_PATTERN.search(text):
            fail(f"Email address found in public surface: {path.relative_to(ROOT)}")
        if SECRET_PATTERN.search(text):
            fail(f"Possible secret assignment found in {path.relative_to(ROOT)}")
        if f"[{unresolved_marker}" in lowered or f"{unresolved_marker}:" in lowered:
            fail(f"Unresolved TODO found in {path.relative_to(ROOT)}")

    local_config = ROOT / ".studio-team" / "team.yaml"
    if local_config.exists():
        fail("Local .studio-team/team.yaml must not be committed")


def main() -> int:
    try:
        catalog_skills = validate_catalog()
        validate_skills(catalog_skills)
        validate_manifests()
        validate_team_example(catalog_skills)
        validate_public_surface()
    except ValidationError as error:
        print(f"VALIDATION FAILED: {error}", file=sys.stderr)
        return 1

    print("Validated 15 skills, 3 client manifests, 2 marketplaces, and public-safety rules.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
