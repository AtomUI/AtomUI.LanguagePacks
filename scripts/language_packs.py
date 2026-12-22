"""The authoritative list of languages, modules and packages that this repository builds.

Every other script, the solution file and the release manifest derive their package sets from this file. A language
tag is always stored explicitly; it is never inferred from a package ID or directory name.

Usage:
    python scripts/language_packs.py list                # print every package ID
    python scripts/language_packs.py list --json         # machine-readable package plan
    python scripts/language_packs.py scaffold            # create missing project files (never touches .xlf files)
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SOURCE_ROOT = REPO_ROOT / "src"
SOLUTION_FILE = REPO_ROOT / "AtomUI.LanguagePacks.slnx"


@dataclass(frozen=True)
class Language:
    tag: str            # canonical BCP 47 tag, written to AtomUILanguageTag and XLIFF trgLang
    suffix: str         # PascalCase package suffix; keeps language, script and region boundaries
    english_name: str
    native_name: str
    direction: str = "ltr"


@dataclass(frozen=True)
class Module:
    module_id: str      # AtomUILanguageModuleId published by the component package
    package_id: str     # component package that carries the authoritative en-US contract


LANGUAGES: tuple[Language, ...] = (
    Language("ja-JP", "JaJP", "Japanese", "日本語"),
    Language("ko-KR", "KoKR", "Korean", "한국어"),
    Language("de-DE", "DeDE", "German", "Deutsch"),
    Language("fr-FR", "FrFR", "French", "Français"),
    Language("es-ES", "EsES", "Spanish (Spain)", "Español (España)"),
    Language("ru-RU", "RuRU", "Russian", "Русский"),
    Language("it-IT", "ItIT", "Italian", "Italiano"),
    Language("ar-SA", "ArSA", "Arabic (Saudi Arabia)", "العربية (السعودية)", "rtl"),
    Language("tr-TR", "TrTR", "Turkish", "Türkçe"),
    Language("vi-VN", "ViVN", "Vietnamese", "Tiếng Việt"),
)

# Only modules that own Catalogs in the pinned AtomUI version. Order is the aggregate dependency order.
MODULES: tuple[Module, ...] = (
    Module("AtomUI.Controls", "AtomUI.Controls"),
    Module("AtomUI.Desktop.Controls", "AtomUI.Desktop.Controls"),
    Module("AtomUI.Desktop.Controls.DataGrid", "AtomUI.Desktop.Controls.DataGrid"),
    Module("AtomUI.Desktop.Controls.ColorPicker", "AtomUI.Desktop.Controls.ColorPicker"),
)

# Packages released by AtomUI/AtomUI itself. This repository must never publish them.
RESERVED_LANGUAGE_TAGS = frozenset({"en-US", "zh-CN", "zh-TW", "pt-BR"})

# The AtomUI packages whose versions must all equal build/Versions.props AtomUIVersion.
ATOMUI_DEPENDENCIES: tuple[str, ...] = ("AtomUI.Generator",) + tuple(m.package_id for m in MODULES)


def module_package_id(module: Module, language: Language) -> str:
    return f"{module.module_id}.I18n.{language.suffix}"


def aggregate_package_id(language: Language) -> str:
    return f"AtomUI.I18n.{language.suffix}"


def language_dir(language: Language) -> Path:
    return SOURCE_ROOT / language.tag


def project_path(package_id: str, language: Language) -> Path:
    return language_dir(language) / package_id / f"{package_id}.csproj"


def package_plan() -> list[dict]:
    plan = []
    for language in LANGUAGES:
        for module in MODULES:
            package_id = module_package_id(module, language)
            plan.append({
                "id": package_id,
                "role": "Module",
                "languageTag": language.tag,
                "moduleId": module.module_id,
                "project": project_path(package_id, language).relative_to(REPO_ROOT).as_posix(),
            })
        package_id = aggregate_package_id(language)
        plan.append({
            "id": package_id,
            "role": "Aggregate",
            "languageTag": language.tag,
            "dependencies": [module_package_id(m, language) for m in MODULES],
            "project": project_path(package_id, language).relative_to(REPO_ROOT).as_posix(),
        })
    return plan


def validate_registry() -> None:
    tags = [l.tag for l in LANGUAGES]
    if len(set(tags)) != len(tags):
        raise SystemExit("Duplicate language tag in LANGUAGES.")
    if RESERVED_LANGUAGE_TAGS & set(tags):
        raise SystemExit(f"Reserved AtomUI language in LANGUAGES: {sorted(RESERVED_LANGUAGE_TAGS & set(tags))}")
    for language in LANGUAGES:
        expected = "".join(part[:1].upper() + part[1:].lower() if len(part) > 2 or i == 0 else part.upper()
                           for i, part in enumerate(language.tag.split("-")))
        if language.suffix != expected:
            raise SystemExit(f"{language.tag} must use package suffix {expected}, not {language.suffix}.")


MODULE_PROJECT = """<Project Sdk="Microsoft.NET.Sdk">
    <PropertyGroup>
        <Description>Static {english} ({tag}) translations for {module}.</Description>
        <AtomUIBuildLanguagePackage>true</AtomUIBuildLanguagePackage>
        <AtomUILanguageTag>{tag}</AtomUILanguageTag>
        <AtomUILanguageModuleId>{module}</AtomUILanguageModuleId>
    </PropertyGroup>

    <ItemGroup>
        <!-- Author-time contract only: provides the published en-US Catalogs and makes the pack Verified. -->
        <PackageReference Include="{component}" PrivateAssets="all" />
    </ItemGroup>
</Project>
"""

AGGREGATE_PROJECT = """<Project Sdk="Microsoft.NET.Sdk">
    <PropertyGroup>
        <Description>Aggregate {english} ({tag}) translations for official AtomUI components.</Description>
        <AtomUILanguagePackAggregateSuffix>{suffix}</AtomUILanguagePackAggregateSuffix>
    </PropertyGroup>

    <!-- Build order only. The exact [version] dependencies are declared by build/LanguagePack.Aggregate.nuspec. -->
    <ItemGroup>
{references}
    </ItemGroup>
</Project>
"""


def write_if_missing(path: Path, content: str, created: list[Path]) -> None:
    if path.exists():
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
    created.append(path)


def scaffold() -> list[Path]:
    created: list[Path] = []
    for language in LANGUAGES:
        for module in MODULES:
            package_id = module_package_id(module, language)
            write_if_missing(project_path(package_id, language), MODULE_PROJECT.format(
                english=language.english_name, tag=language.tag, module=module.module_id,
                component=module.package_id), created)
        references = "\n".join(
            f'        <ProjectReference Include="../{pid}/{pid}.csproj" ReferenceOutputAssembly="false" />'
            for pid in (module_package_id(m, language) for m in MODULES))
        package_id = aggregate_package_id(language)
        write_if_missing(project_path(package_id, language), AGGREGATE_PROJECT.format(
            english=language.english_name, tag=language.tag, suffix=language.suffix, references=references), created)
    write_solution()
    return created


def write_solution() -> None:
    lines = ["<Solution>"]
    for language in LANGUAGES:
        lines.append(f'  <Folder Name="/src/{language.tag}/">')
        for module in MODULES:
            pid = module_package_id(module, language)
            lines.append(f'    <Project Path="{project_path(pid, language).relative_to(REPO_ROOT).as_posix()}" />')
        pid = aggregate_package_id(language)
        lines.append(f'    <Project Path="{project_path(pid, language).relative_to(REPO_ROOT).as_posix()}" />')
        lines.append("  </Folder>")
    tests = sorted((REPO_ROOT / "tests").glob("*/*.csproj"))
    if tests:
        lines.append('  <Folder Name="/tests/">')
        lines.extend(f'    <Project Path="{t.relative_to(REPO_ROOT).as_posix()}" />' for t in tests)
        lines.append("  </Folder>")
    lines.append("</Solution>")
    SOLUTION_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    list_parser = sub.add_parser("list", help="print the package plan")
    list_parser.add_argument("--json", action="store_true")
    list_parser.add_argument("--role", choices=["Module", "Aggregate"])
    sub.add_parser("scaffold", help="create missing project files and regenerate the solution")
    args = parser.parse_args(argv)

    validate_registry()
    if args.command == "list":
        plan = [p for p in package_plan() if not args.role or p["role"] == args.role]
        print(json.dumps(plan, indent=2, ensure_ascii=False) if args.json else "\n".join(p["id"] for p in plan))
    elif args.command == "scaffold":
        for path in scaffold():
            print(f"created {path.relative_to(REPO_ROOT).as_posix()}")
        print(f"wrote {SOLUTION_FILE.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
