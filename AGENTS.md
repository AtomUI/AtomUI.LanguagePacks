# AGENTS.md

Official AtomUI static language packs. Read [docs/engineering/workflow.md](docs/engineering/workflow.md) before
changing anything and [docs/engineering/release.md](docs/engineering/release.md) before touching the release workflow.

- `scripts/language_packs.py` is the only list of languages, modules and packages. Never add a project by hand.
- `build/Versions.props` AtomUIVersion must be the latest AtomUI on nuget.org. Never reference AtomUI source.
- Never edit XLIFF `source`, `file id`, `unit id` or move XLIFF files; re-export with `AtomUIExportLanguageTemplates`.
- Never promote units to `final` without a recorded human review (`scripts/promote_final.py`, docs/reviews Review log).
- After changing XLIFF run `python scripts/review_report.py`, `python scripts/lint_xliff.py` and the unit tests.
- Commit messages carry no AI or tool attribution.
