"""Regenerate the review checklist of every language in docs/reviews/<tag>.md from the XLIFF files.

The part of each file above the generated marker (glossary, decisions, review log) is maintained by hand and kept.
Everything below the marker is rewritten: one table per module and Catalog with the English source, the target,
and the state of each unit.

Usage:
    python scripts/review_report.py            # rewrite docs/reviews/*.md
    python scripts/review_report.py --check    # fail if any checklist is out of date (CI)
"""
from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import language_packs  # noqa: E402

NS = "{urn:oasis:names:tc:xliff:document:2.0}"
MARKER = "<!-- generated: scripts/review_report.py — edits below this line are overwritten -->"
REVIEWS = language_packs.REPO_ROOT / "docs" / "reviews"

HEADER = """# {english} ({tag}) translation review

Language tag: `{tag}` · Package suffix: `{suffix}` · Text direction: {direction}

## Review status

- Draft: AI-generated first translation, state `translated`. Not reviewed.
- Promote a unit to `final` only after human review. The release workflow requires every unit to be `final`.

## Glossary and decisions

| English | {tag} | Note |
|---|---|---|

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|

"""


def cell(text: str) -> str:
    return "`(empty string)`" if text == "" else text.replace("|", "\\|").replace("\n", "<br>")


def generated_section(language: language_packs.Language) -> str:
    lines = [MARKER, "", "## Checklist", ""]
    totals: Counter = Counter()
    for module in language_packs.MODULES:
        package_id = language_packs.module_package_id(module, language)
        project_dir = language_packs.project_path(package_id, language).parent
        lines += [f"### {package_id}", ""]
        for path in sorted((project_dir / "Localization").rglob("*.xlf")):
            for file_element in ET.parse(path).getroot().iter(f"{NS}file"):
                lines += [f"Catalog: `{file_element.get('id')}`", "", "| Key | English source | Target | State |",
                          "|---|---|---|---|"]
                for unit in file_element.iter(f"{NS}unit"):
                    segment = unit.find(f"{NS}segment")
                    target = segment.find(f"{NS}target")
                    state = "obsolete" if unit.get("translate") == "no" else (target.get("state") or "initial")
                    totals[state] += 1
                    lines.append(f"| {unit.get('id')} | {cell(segment.find(f'{NS}source').text or '')} | "
                                 f"{cell(target.text or '')} | {state} |")
                lines.append("")
    summary = ", ".join(f"{state} {count}" for state, count in sorted(totals.items()))
    lines.insert(2, f"Units: {sum(totals.values())} ({summary}).")
    lines.insert(3, "")
    return "\n".join(lines).rstrip("\n") + "\n"


def render(language: language_packs.Language) -> str:
    path = REVIEWS / f"{language.tag}.md"
    if path.exists() and MARKER in path.read_text(encoding="utf-8"):
        head = path.read_text(encoding="utf-8").split(MARKER, 1)[0]
    else:
        head = HEADER.format(english=language.english_name, tag=language.tag, suffix=language.suffix,
                             direction="right-to-left" if language.direction == "rtl" else "left-to-right")
    return head + generated_section(language)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    REVIEWS.mkdir(parents=True, exist_ok=True)
    stale = []
    for language in language_packs.LANGUAGES:
        path = REVIEWS / f"{language.tag}.md"
        content = render(language)
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != content:
            if args.check:
                stale.append(path.name)
            else:
                path.write_text(content, encoding="utf-8", newline="\n")
                print(f"wrote {path.relative_to(language_packs.REPO_ROOT).as_posix()}")
    if stale:
        print(f"ERROR: review checklists are out of date: {', '.join(stale)}. Run scripts/review_report.py.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
