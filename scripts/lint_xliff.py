"""Validate every language-pack XLIFF file without building.

Pull requests run this for drafts. The release runs it with --require-final: an official package ships only when
every unit has been reviewed and promoted to the final state. AtomUI's pack task checks the full Catalog contract
again against the published en-US sources.

Usage:
    python scripts/lint_xliff.py                     # structure, identity, placeholders, states
    python scripts/lint_xliff.py --require-final     # also require state="final" on every active unit
    python scripts/lint_xliff.py --summary           # print per-language state counts
"""
from __future__ import annotations

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import language_packs  # noqa: E402

NS = "urn:oasis:names:tc:xliff:document:2.0"
Q = {"x": NS}
STATES = {"initial", "translated", "reviewed", "final"}
# .NET composite format items ({0}, {1:N2}) and AtomUI named template tokens (${Total}).
PLACEHOLDER = re.compile(r"\$\{[A-Za-z_][A-Za-z0-9_]*\}|(?<!\{)\{\d+(?:,-?\d+)?(?::[^{}]*)?\}(?!\})")


def placeholders(text: str) -> Counter:
    return Counter(PLACEHOLDER.findall(text or ""))


def has_unbalanced_braces(text: str) -> bool:
    stripped = PLACEHOLDER.sub("", (text or "").replace("{{", "").replace("}}", ""))
    return "{" in stripped or "}" in stripped


def lint_file(path: Path, language: language_packs.Language, require_final: bool,
              counts: Counter) -> list[str]:
    errors: list[str] = []
    rel = path.relative_to(language_packs.REPO_ROOT).as_posix()

    def error(message: str) -> None:
        errors.append(f"{rel}: {message}")

    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        return [f"{rel}: not well-formed XML ({exc})"]
    if root.tag != f"{{{NS}}}xliff":
        error(f"root element must be xliff in namespace {NS}")
    if root.get("version") != "2.1":
        error("xliff version must be 2.1")
    if root.get("srcLang") != "en-US":
        error("srcLang must be en-US")
    if root.get("trgLang") != language.tag:
        error(f"trgLang must be {language.tag}, not {root.get('trgLang')}")
    if path.name != f"{language.tag}.xlf":
        error(f"file name must be {language.tag}.xlf")

    files = root.findall("x:file", Q)
    if not files:
        error("contains no <file> element")
    for file_element in files:
        file_id = file_element.get("id") or ""
        if not file_id.endswith("LangResourceKind"):
            error(f"file id {file_id!r} is not a Catalog enum metadata name")
        seen: set[str] = set()
        for unit in file_element.findall("x:unit", Q):
            unit_id = unit.get("id") or ""
            where = f"{file_id}/{unit_id}"
            if unit_id in seen:
                error(f"duplicate unit {where}")
            seen.add(unit_id)
            if unit.get("translate") == "no":
                counts["obsolete"] += 1
                continue
            segment = unit.find("x:segment", Q)
            source = segment.find("x:source", Q) if segment is not None else None
            target = segment.find("x:target", Q) if segment is not None else None
            if source is None or target is None:
                error(f"{where} must contain one segment with source and target")
                continue
            state = target.get("state") or segment.get("state") or "initial"
            counts[state] += 1
            if state not in STATES:
                error(f"{where} has unknown state {state!r}")
            if (target.get("subState") or segment.get("subState") or "").startswith("needs-"):
                error(f"{where} has pending subState {target.get('subState') or segment.get('subState')}")
            source_text, target_text = source.text or "", target.text or ""
            if state == "initial":
                error(f"{where} is untranslated (state initial)")
            elif source_text and not target_text.strip():
                error(f"{where} has an empty target for a non-empty source")
            if placeholders(source_text) != placeholders(target_text):
                error(f"{where} placeholders differ: source {sorted(placeholders(source_text))}, "
                      f"target {sorted(placeholders(target_text))}")
            if has_unbalanced_braces(target_text):
                error(f"{where} target has an unescaped brace")
            if target_text != target_text.strip():
                error(f"{where} target has leading or trailing whitespace")
            if require_final and state != "final":
                error(f"{where} is {state}; the release requires final")
    return errors


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--require-final", action="store_true")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args(argv)

    language_packs.validate_registry()
    errors: list[str] = []
    for language in language_packs.LANGUAGES:
        counts: Counter = Counter()
        for module in language_packs.MODULES:
            package_id = language_packs.module_package_id(module, language)
            project_dir = language_packs.project_path(package_id, language).parent
            files = sorted((project_dir / "Localization").rglob("*.xlf"))
            if not files:
                errors.append(f"{package_id}: no XLIFF files under Localization/")
            for path in files:
                errors.extend(lint_file(path, language, args.require_final, counts))
        stray = [p for p in language_packs.language_dir(language).rglob("*.xlf")
                 if p.name != f"{language.tag}.xlf"]
        errors.extend(f"{p.relative_to(language_packs.REPO_ROOT).as_posix()}: unexpected XLIFF file" for p in stray)
        if args.summary:
            states = ", ".join(f"{k}={counts[k]}" for k in ("initial", "translated", "reviewed", "final", "obsolete")
                               if counts[k])
            print(f"{language.tag}: {sum(counts.values()) - counts['obsolete']} active units ({states})")

    for message in errors:
        print(f"ERROR: {message}")
    print(f"{len(errors)} problem(s) found." if errors else "All XLIFF files are valid.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
