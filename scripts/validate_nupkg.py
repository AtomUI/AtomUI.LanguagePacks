"""Validate the packed language packs and write the release manifest.

Checks the complete package set from scripts/language_packs.py against the .nupkg files in one directory:

* every expected package exists at exactly the target version and no other package is present;
* every package declares logo.png as its icon and embeds the repository logo at the package root;
* a module package contains only its nuspec, README, icon, license, buildTransitive/<id>.props, the generated
  AtomUI.LanguagePack.xml and <tag>.xlf files: no assemblies, analyzers, build logic or package dependencies;
* every props item is a Verified StaticLanguagePack input of the expected package, module and language;
* every packed XLIFF unit is final;
* an aggregate package carries no payload and depends exactly on the same-language module packages at [version].

Usage:
    python scripts/validate_nupkg.py --packages .artifacts/Nuget/Release
    python scripts/validate_nupkg.py --packages <dir> --manifest <dir>/release-manifest.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import language_packs  # noqa: E402
from check_atomui_version import pinned_atomui_version  # noqa: E402

XLIFF = "{urn:oasis:names:tc:xliff:document:2.0}"
OPC_ENTRIES = re.compile(r"^(_rels/\.rels|\[Content_Types\]\.xml|package/services/metadata/core-properties/[^/]+\.psmdcp"
                         r"|\.signature\.p7s)$")
COMMON_ENTRIES = {"LICENSE", "README.nuget.md", "logo.png"}
FINGERPRINT = re.compile(r"^[0-9a-f]{64}$")


def strip_ns(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def read_nuspec(archive: zipfile.ZipFile, package_id: str) -> ET.Element:
    return ET.fromstring(archive.read(f"{package_id}.nuspec"))


def nuspec_dependencies(nuspec: ET.Element) -> list[tuple[str, str]]:
    return [(e.get("id"), e.get("version")) for e in nuspec.iter() if strip_ns(e.tag) == "dependency"]


def nuspec_value(nuspec: ET.Element, name: str) -> str | None:
    for element in nuspec.iter():
        if strip_ns(element.tag) == name:
            return (element.text or "").strip()
    return None


def check_common(archive: zipfile.ZipFile, package: dict, version: str, errors: list[str]) -> ET.Element:
    nuspec = read_nuspec(archive, package["id"])
    if nuspec_value(nuspec, "id") != package["id"]:
        errors.append(f"{package['id']}: nuspec id is {nuspec_value(nuspec, 'id')}")
    if nuspec_value(nuspec, "version") != version:
        errors.append(f"{package['id']}: nuspec version is {nuspec_value(nuspec, 'version')}, expected {version}")
    for entry in COMMON_ENTRIES:
        if entry not in archive.namelist():
            errors.append(f"{package['id']}: missing {entry}")
    if nuspec_value(nuspec, "icon") != "logo.png":
        errors.append(f"{package['id']}: nuspec icon must be logo.png")
    if "logo.png" in archive.namelist():
        if archive.read("logo.png") != (language_packs.REPO_ROOT / "resources" / "logo.png").read_bytes():
            errors.append(f"{package['id']}: logo.png differs from resources/logo.png")
    return nuspec


def check_module(archive: zipfile.ZipFile, package: dict, version: str, errors: list[str]) -> None:
    package_id, tag, module_id = package["id"], package["languageTag"], package["moduleId"]
    nuspec = check_common(archive, package, version, errors)
    if nuspec_dependencies(nuspec):
        errors.append(f"{package_id}: a module package must not declare dependencies")

    props_entry = f"buildTransitive/{package_id}.props"
    manifest_entry = "contentFiles/any/any/AtomUI.LanguagePack.xml"
    xliff_entries = []
    for name in archive.namelist():
        if OPC_ENTRIES.match(name) or name in COMMON_ENTRIES or name in (f"{package_id}.nuspec", props_entry,
                                                                         manifest_entry):
            continue
        if name.startswith("contentFiles/any/any/") and name.endswith(f"/{tag}.xlf"):
            xliff_entries.append(name)
            continue
        errors.append(f"{package_id}: unexpected package entry {name}")
    for required in (props_entry, manifest_entry):
        if required not in archive.namelist():
            errors.append(f"{package_id}: missing {required}")
            return
    if not xliff_entries:
        errors.append(f"{package_id}: contains no {tag}.xlf")

    props = ET.fromstring(archive.read(props_entry))
    items = [e for e in props.iter() if strip_ns(e.tag) == "AtomUILanguage" and e.get("Include")]
    included = set()
    for item in items:
        include = item.get("Include").replace("$(MSBuildThisFileDirectory)../", "")
        included.add(include)
        expected = {
            "AtomUILanguageSourceKind": "StaticLanguagePack",
            "AtomUILanguageSourceIdentity": package_id,
            "AtomUILanguageModuleId": module_id,
            "AtomUILanguageContractValidation": "Verified",
        }
        for key, value in expected.items():
            if item.get(key) != value:
                errors.append(f"{package_id}: {include} has {key}={item.get(key)!r}, expected {value!r}")
        if not FINGERPRINT.match(item.get("AtomUILanguageSourceFingerprint") or ""):
            errors.append(f"{package_id}: {include} has no valid source fingerprint")
    if included != set(xliff_entries):
        errors.append(f"{package_id}: props items {sorted(included)} differ from packed XLIFF {sorted(xliff_entries)}")

    manifest = ET.fromstring(archive.read(manifest_entry))
    if manifest.get("packageId") != package_id or manifest.get("language") != tag:
        errors.append(f"{package_id}: AtomUI.LanguagePack.xml identity is "
                      f"{manifest.get('packageId')}/{manifest.get('language')}")
    for catalog in manifest:
        if catalog.get("moduleId") != module_id:
            errors.append(f"{package_id}: manifest Catalog {catalog.get('catalogId')} belongs to {catalog.get('moduleId')}")

    for entry in xliff_entries:
        root = ET.fromstring(archive.read(entry))
        if root.get("trgLang") != tag or root.get("srcLang") != "en-US":
            errors.append(f"{package_id}: {entry} has languages {root.get('srcLang')}->{root.get('trgLang')}")
        for unit in root.iter(f"{XLIFF}unit"):
            if unit.get("translate") == "no":
                continue
            target = unit.find(f"{XLIFF}segment/{XLIFF}target")
            state = target.get("state") if target is not None else None
            if state != "final":
                errors.append(f"{package_id}: {entry} unit {unit.get('id')} is {state}, expected final")


def check_aggregate(archive: zipfile.ZipFile, package: dict, version: str, errors: list[str]) -> None:
    package_id = package["id"]
    nuspec = check_common(archive, package, version, errors)
    for name in archive.namelist():
        if not (OPC_ENTRIES.match(name) or name in COMMON_ENTRIES or name == f"{package_id}.nuspec"):
            errors.append(f"{package_id}: an aggregate package must not contain {name}")
    expected = [(dependency, f"[{version}]") for dependency in package["dependencies"]]
    if sorted(nuspec_dependencies(nuspec)) != sorted(expected):
        errors.append(f"{package_id}: dependencies {nuspec_dependencies(nuspec)}, expected {expected}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--packages", required=True, type=Path, help="directory that holds the .nupkg files")
    parser.add_argument("--manifest", type=Path, help="write release-manifest.json here after validation")
    args = parser.parse_args(argv)

    language_packs.validate_registry()
    version = pinned_atomui_version()
    plan = language_packs.package_plan()
    expected_names = {f"{p['id']}.{version}.nupkg": p for p in plan}
    actual_names = {p.name for p in args.packages.glob("*.nupkg")}
    errors = [f"missing package {name}" for name in sorted(expected_names.keys() - actual_names)]
    errors += [f"unexpected package {name}" for name in sorted(actual_names - expected_names.keys())]

    for name, package in sorted(expected_names.items()):
        path = args.packages / name
        if not path.exists():
            continue
        with zipfile.ZipFile(path) as archive:
            (check_module if package["role"] == "Module" else check_aggregate)(archive, package, version, errors)

    for message in errors:
        print(f"ERROR: {message}")
    if errors:
        print(f"{len(errors)} problem(s) found.")
        return 1
    print(f"Validated {len(expected_names)} packages at version {version}.")

    if args.manifest:
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=language_packs.REPO_ROOT, text=True).strip()
        manifest = {
            "commit": commit,
            "version": version,
            "atomui": {"version": version},
            "buildAttempt": int(os.environ.get("GITHUB_RUN_ATTEMPT", "1")),
            "packages": [{"id": expected_names[name]["id"], "fileName": name, "sha256": sha256(args.packages / name)}
                         for name in sorted(expected_names)],
        }
        args.manifest.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {args.manifest} for commit {commit}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
