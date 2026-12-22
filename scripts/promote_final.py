"""Record a completed human review: promote reviewed units to state="final".

Only run this after a reviewer approved the units, and add a line to the Review log in docs/reviews/<tag>.md.
The edit is textual, so the XLIFF layout produced by AtomUIExportLanguageTemplates is preserved.

Usage:
    python scripts/promote_final.py --language ja-JP                         # every unit of the language
    python scripts/promote_final.py --language ja-JP --catalog AtomUI.Desktop.Controls.Localization.DialogLangResourceKind
    python scripts/promote_final.py --language ja-JP --catalog <file id> --key Ok --key Cancel
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import language_packs  # noqa: E402

FILE = re.compile(r'<file id="([^"]+)">(.*?)</file>', re.S)
UNIT = re.compile(r'(<unit id="([^"]+)">\s*<segment>\s*<source>.*?</source>\s*<target state=")(translated|reviewed)(")',
                  re.S)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--language", required=True)
    parser.add_argument("--catalog", help="XLIFF file id (Catalog enum metadata name)")
    parser.add_argument("--key", action="append", help="unit id; repeat for several keys (requires --catalog)")
    args = parser.parse_args(argv)
    if args.key and not args.catalog:
        parser.error("--key requires --catalog")
    language = next((l for l in language_packs.LANGUAGES if l.tag == args.language), None)
    if language is None:
        parser.error(f"unknown language {args.language}")

    promoted, found_keys = 0, set()
    for path in sorted(language_packs.language_dir(language).rglob(f"{language.tag}.xlf")):
        text = path.read_text(encoding="utf-8")

        def promote_file(match: re.Match) -> str:
            nonlocal promoted
            file_id, body = match.group(1), match.group(2)
            if args.catalog and file_id != args.catalog:
                return match.group(0)

            def promote_unit(unit: re.Match) -> str:
                nonlocal promoted
                if args.key and unit.group(2) not in args.key:
                    return unit.group(0)
                found_keys.add(unit.group(2))
                promoted += 1
                return unit.group(1) + "final" + unit.group(4)

            return match.group(0).replace(body, UNIT.sub(promote_unit, body))

        updated = FILE.sub(promote_file, text)
        if updated != text:
            path.write_text(updated, encoding="utf-8", newline="\n")
    if args.key and set(args.key) - found_keys:
        print(f"ERROR: no translated or reviewed unit for {sorted(set(args.key) - found_keys)} in {args.catalog}.")
        return 1
    print(f"Promoted {promoted} unit(s) of {language.tag} to final. Record the review in docs/reviews/{language.tag}.md "
          "and run scripts/review_report.py.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
