#!/usr/bin/env python3
"""Check README.md entries against the format rules in CONTRIBUTING.md.

awesome-lint covers the general awesome-list rules. This script covers the
rules specific to this list: entry format, alphabetical order, duplicate
links, description length, pricing wording and tracking parameters.
"""

import re
import sys
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"
MAX_DESCRIPTION = 150
SKIP_SECTIONS = {"Contents"}
# A pricing note opens with one of the forms in CONTRIBUTING.md.
PRICING_FORMS = ("free,", "free ", "paid,", "paid ", "pay as you go", "enterprise, contact sales.")
ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>https?://[^)\s]+)\) - (?P<rest>.+)$")


def main() -> int:
    errors = []
    seen_urls = {}
    entries = 0
    section = None
    previous = None

    for number, line in enumerate(README.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## ") or line.startswith("### "):
            section = line.lstrip("#").strip()
            previous = None
            continue
        if section in SKIP_SECTIONS or not line.startswith("- "):
            continue

        where = f"README.md:{number}"
        match = ENTRY.match(line)
        if not match:
            errors.append(f"{where}: entry must look like '- [Name](https://url) - Description.'")
            continue

        entries += 1
        name, url, rest = match["name"], match["url"], match["rest"]

        if not rest.endswith("."):
            errors.append(f"{where}: {name}: entry must end with a period")
        if "](" in rest:
            errors.append(f"{where}: {name}: no links inside the description")
        if "utm_" in url or "ref=" in url:
            errors.append(f"{where}: {name}: remove tracking or referral parameters from the link")

        description, _, pricing = rest.partition(" Pricing: ")
        if len(description) > MAX_DESCRIPTION:
            errors.append(f"{where}: {name}: description is {len(description)} characters, max {MAX_DESCRIPTION}")
        vendor = re.sub(r"\s+(MCP Server|MCP|APIs?)$", "", name)
        if description.lower().startswith(vendor.lower()):
            errors.append(f"{where}: {name}: description must not start with the entry's name")
        if pricing and not pricing.startswith(PRICING_FORMS):
            errors.append(f"{where}: {name}: pricing note must use a form from CONTRIBUTING.md")

        key = url.rstrip("/").lower()
        if key in seen_urls:
            errors.append(f"{where}: {name}: duplicate link, first used on line {seen_urls[key]}")
        seen_urls.setdefault(key, number)

        sort_key = name.casefold()
        if previous is not None and sort_key < previous:
            errors.append(f"{where}: {name}: not in alphabetical order in '{section}'")
        previous = sort_key

    for error in errors:
        print(error)
    print(f"{entries} entries checked, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
