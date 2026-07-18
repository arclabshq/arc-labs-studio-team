#!/usr/bin/env python3
"""Prompt for eight role names and print portable team YAML to stdout."""

from __future__ import annotations

import argparse
import json
import sys


ROLES = (
    ("chief-of-staff", "Chief of Staff"),
    ("product-manager", "Product Manager"),
    ("tech-lead", "Tech Lead"),
    ("data-ai-lead", "Data & AI Lead"),
    ("design-lead", "Design Lead"),
    ("content-lead", "Content Lead"),
    ("video-producer", "Video Producer"),
    ("researcher", "Researcher"),
)


def parse_overrides(values: list[str]) -> dict[str, str]:
    valid_ids = {role_id for role_id, _ in ROLES}
    result: dict[str, str] = {}
    for value in values:
        if "=" not in value:
            raise ValueError(f"Expected ROLE_ID=NAME, received: {value}")
        role_id, name = value.split("=", 1)
        role_id = role_id.strip()
        name = name.strip()
        if role_id not in valid_ids:
            raise ValueError(f"Unknown role ID: {role_id}")
        if not name:
            raise ValueError(f"Display name cannot be empty: {role_id}")
        result[role_id] = name
    return result


def prompt_for_name(role_title: str) -> str:
    print(
        f"What would you like to call the {role_title}? [{role_title}]: ",
        end="",
        file=sys.stderr,
        flush=True,
    )
    value = sys.stdin.readline()
    if value == "":
        raise EOFError("Input ended before all roles were named")
    return value.strip() or role_title


def render_yaml(names: dict[str, str]) -> str:
    lines = ["version: 1", "roles:"]
    for role_id, role_title in ROLES:
        display_name = names.get(role_id, role_title)
        lines.extend(
            (
                f"  {role_id}:",
                f"    display_name: {json.dumps(display_name, ensure_ascii=False)}",
            )
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Name the eight Studio Team roles and print YAML to stdout."
    )
    parser.add_argument(
        "--defaults",
        action="store_true",
        help="Use role titles as display names without prompting.",
    )
    parser.add_argument(
        "--set",
        action="append",
        default=[],
        metavar="ROLE_ID=NAME",
        help="Set one display name. Repeat for multiple roles.",
    )
    args = parser.parse_args()

    try:
        names = parse_overrides(args.set)
        if not args.defaults:
            if not sys.stdin.isatty():
                missing = [role_id for role_id, _ in ROLES if role_id not in names]
                if missing:
                    parser.error(
                        "interactive input is unavailable; use --defaults or --set for every role"
                    )
            for role_id, role_title in ROLES:
                if role_id not in names:
                    names[role_id] = prompt_for_name(role_title)
    except (ValueError, EOFError) as error:
        parser.error(str(error))

    sys.stdout.write(render_yaml(names))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
