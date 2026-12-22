"""Check that this repository builds against exactly the latest AtomUI version published on nuget.org.

The latest version is the highest listed SemVer 2.0 version (prereleases included) of every AtomUI dependency in
scripts/language_packs.py. All of them must agree, and build/Versions.props AtomUIVersion must equal it. The script
also checks that every AtomUI dependency is pinned exactly in Directory.Packages.props and that no project
overrides a package version.

Usage:
    python scripts/check_atomui_version.py                    # fail on any mismatch (release)
    python scripts/check_atomui_version.py --warn-only        # report a mismatch as a CI warning (pull requests)
    python scripts/check_atomui_version.py --require-unpublished
                                                              # also fail if the target language-pack version exists
"""
from __future__ import annotations

import argparse
import gzip
import json
import os
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from functools import cmp_to_key
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import language_packs  # noqa: E402

REPO_ROOT = language_packs.REPO_ROOT
REGISTRATION = "https://api.nuget.org/v3/registration5-gz-semver2/{id}/index.json"
USER_AGENT = "AtomUI.LanguagePacks-version-check"
SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)(?:\.(\d+))?(?:-([0-9A-Za-z.-]+))?(?:\+[0-9A-Za-z.-]+)?$")


def parse_version(text: str) -> tuple[tuple[int, int, int, int], list[str]]:
    match = SEMVER.match(text)
    if not match:
        raise ValueError(f"Not a NuGet SemVer version: {text}")
    major, minor, patch, revision, pre = match.groups()
    return (int(major), int(minor), int(patch), int(revision or 0)), (pre.split(".") if pre else [])


def compare_versions(left: str, right: str) -> int:
    (lcore, lpre), (rcore, rpre) = parse_version(left), parse_version(right)
    if lcore != rcore:
        return -1 if lcore < rcore else 1
    if not lpre or not rpre:
        return (len(rpre) > 0) - (len(lpre) > 0)  # a release sorts above its prereleases
    for a, b in zip(lpre, rpre):
        if a == b:
            continue
        if a.isdigit() and b.isdigit():
            return -1 if int(a) < int(b) else 1
        if a.isdigit() != b.isdigit():
            return -1 if a.isdigit() else 1  # numeric identifiers sort below alphanumeric ones
        return -1 if a < b else 1
    return (len(lpre) > len(rpre)) - (len(lpre) < len(rpre))


def latest_version(versions: list[str]) -> str:
    return sorted(versions, key=cmp_to_key(compare_versions))[-1]


def fetch_json(url: str):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(request, timeout=60) as response:
        body = response.read()
        if response.headers.get("Content-Encoding") == "gzip" or body[:2] == b"\x1f\x8b":
            body = gzip.decompress(body)
    return json.loads(body)


def listed_versions(package_id: str) -> list[str]:
    try:
        index = fetch_json(REGISTRATION.format(id=package_id.lower()))
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return []
        raise
    versions = []
    for page in index.get("items", []):
        items = page.get("items")
        if items is None:
            items = fetch_json(page["@id"]).get("items", [])
        for leaf in items:
            entry = leaf["catalogEntry"]
            if entry.get("listed", True):
                versions.append(entry["version"])
    return versions


def published_versions(package_id: str) -> set[str]:
    """Every version on nuget.org, listed or not: an unlisted version still blocks a new push."""
    url = f"https://api.nuget.org/v3-flatcontainer/{package_id.lower()}/index.json"
    try:
        return {v.lower() for v in fetch_json(url)["versions"]}
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return set()
        raise


def pinned_atomui_version() -> str:
    root = ET.parse(REPO_ROOT / "build" / "Versions.props").getroot()
    values = [e.text.strip() for e in root.iter("AtomUIVersion") if e.text]
    if len(values) != 1:
        raise SystemExit("build/Versions.props must define AtomUIVersion exactly once.")
    return values[0]


def local_pinning_problems() -> list[str]:
    problems = []
    root = ET.parse(REPO_ROOT / "Directory.Packages.props").getroot()
    pins = {e.get("Include"): e.get("Version") for e in root.iter("PackageVersion")}
    for package_id in language_packs.ATOMUI_DEPENDENCIES:
        if pins.get(package_id) != "[$(AtomUIVersion)]":
            problems.append(f"Directory.Packages.props must pin {package_id} to [$(AtomUIVersion)], "
                            f"not {pins.get(package_id)!r}.")
    # Repository projects take every version from Directory.Packages.props. The consumer fixture builds outside the
    # repository, so it may only pin exactly through the same Versions.props properties.
    fixture_pin = re.compile(r"^\[\$\((AtomUIVersion|AvaloniaVersion)\)\]$")
    for project in sorted(REPO_ROOT.glob("src/**/*.csproj")) + sorted(REPO_ROOT.glob("tests/**/*.csproj")):
        is_fixture = "fixtures" in project.relative_to(REPO_ROOT).parts
        for reference in ET.parse(project).getroot().iter("PackageReference"):
            version = reference.get("Version") or reference.get("VersionOverride")
            if reference.get("VersionOverride") or (version and not (is_fixture and fixture_pin.match(version))):
                problems.append(f"{project.relative_to(REPO_ROOT).as_posix()} sets version {version!r} on "
                                f"{reference.get('Include')}; use Directory.Packages.props (fixtures: "
                                "[$(AtomUIVersion)] or [$(AvaloniaVersion)]).")
    return problems


def report(message: str, warn_only: bool) -> None:
    if os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::{'warning' if warn_only else 'error'}::{message}")
    else:
        print(f"{'WARNING' if warn_only else 'ERROR'}: {message}")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--warn-only", action="store_true", help="report a newer AtomUI version without failing")
    parser.add_argument("--require-unpublished", action="store_true",
                        help="fail if any language package already exists at the target version")
    parser.add_argument("--allow-existing", action="store_true",
                        help="with --require-unpublished: allow existing versions (a publish-job retry)")
    args = parser.parse_args(argv)

    language_packs.validate_registry()
    problems = local_pinning_problems()
    for problem in problems:
        report(problem, warn_only=False)

    pinned = pinned_atomui_version()
    latest = {package_id: latest_version(v) if (v := listed_versions(package_id)) else None
              for package_id in language_packs.ATOMUI_DEPENDENCIES}
    for package_id, version in latest.items():
        print(f"{package_id}: latest listed {version}")
    missing = [p for p, v in latest.items() if v is None]
    if missing:
        report(f"No listed version on nuget.org for {', '.join(missing)}.", warn_only=False)
        return 1
    distinct = set(latest.values())
    if len(distinct) != 1:
        report(f"AtomUI packages disagree on their latest version ({sorted(distinct)}); "
               "the AtomUI release is incomplete. Wait until it finishes.", warn_only=False)
        return 1
    newest = distinct.pop()
    version_mismatch = newest != pinned
    if version_mismatch:
        report(f"build/Versions.props AtomUIVersion is {pinned}, but the latest AtomUI on nuget.org is {newest}. "
               "Update AtomUIVersion, re-export the templates and review the changes.", warn_only=args.warn_only)
    else:
        print(f"AtomUIVersion {pinned} is the latest published AtomUI version.")

    existing = []
    if args.require_unpublished:
        for package in language_packs.package_plan():
            if pinned.lower() in published_versions(package["id"]):
                existing.append(package["id"])
        if existing and not args.allow_existing:
            report(f"Version {pinned} already exists on nuget.org for: {', '.join(existing)}.", warn_only=False)
        elif existing:
            print(f"Retry: {len(existing)} packages already exist at {pinned}; the publish job verifies their content.")
        else:
            print(f"No language package exists at {pinned} yet.")

    failed = bool(problems) or (version_mismatch and not args.warn_only) or (existing and not args.allow_existing)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
