"""Unit tests for the release tooling. Run: python -m unittest discover -s scripts/tests -v"""
import io
import sys
import tempfile
import unittest
import zipfile
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import check_atomui_version as cav  # noqa: E402
import language_packs as lp  # noqa: E402
import lint_xliff  # noqa: E402
import validate_nupkg as vn  # noqa: E402


class VersionOrderingTests(unittest.TestCase):
    def test_prerelease_sorts_below_release(self):
        self.assertEqual(cav.latest_version(["6.4.0-preview.1", "6.3.5"]), "6.4.0-preview.1")
        self.assertEqual(cav.latest_version(["6.4.0-preview.2", "6.4.0"]), "6.4.0")

    def test_numeric_prerelease_identifiers_compare_numerically(self):
        self.assertEqual(cav.latest_version(["6.4.0-preview.10", "6.4.0-preview.9"]), "6.4.0-preview.10")

    def test_rc_sorts_above_preview(self):
        self.assertEqual(cav.latest_version(["6.4.0-preview.3", "6.4.0-rc.1"]), "6.4.0-rc.1")

    def test_invalid_version_is_rejected(self):
        with self.assertRaises(ValueError):
            cav.parse_version("latest")


class RegistryTests(unittest.TestCase):
    def test_registry_is_consistent(self):
        lp.validate_registry()

    def test_reserved_languages_are_not_published_here(self):
        self.assertFalse({l.tag for l in lp.LANGUAGES} & lp.RESERVED_LANGUAGE_TAGS)

    def test_every_language_has_modules_and_one_aggregate(self):
        plan = lp.package_plan()
        self.assertEqual(len(plan), len(lp.LANGUAGES) * (len(lp.MODULES) + 1))
        aggregate = next(p for p in plan if p["id"] == "AtomUI.I18n.JaJP")
        self.assertEqual(aggregate["dependencies"][0], "AtomUI.Controls.I18n.JaJP")


class PlaceholderTests(unittest.TestCase):
    def test_composite_and_named_placeholders(self):
        self.assertEqual(lint_xliff.placeholders("{0} of {1:N0} ${Total}"),
                         Counter({"{0}": 1, "{1:N0}": 1, "${Total}": 1}))

    def test_escaped_braces_are_not_placeholders(self):
        self.assertEqual(lint_xliff.placeholders("{{0}}"), Counter())
        self.assertFalse(lint_xliff.has_unbalanced_braces("{{literal}} {0}"))
        self.assertTrue(lint_xliff.has_unbalanced_braces("{0} }"))

    def test_lint_reports_placeholder_drift(self):
        language = lp.LANGUAGES[0]
        with tempfile.TemporaryDirectory(dir=lp.REPO_ROOT) as temp:
            path = Path(temp) / f"{language.tag}.xlf"
            path.write_text(
                '<?xml version="1.0" encoding="utf-8"?>'
                f'<xliff version="2.1" srcLang="en-US" trgLang="{language.tag}" '
                'xmlns="urn:oasis:names:tc:xliff:document:2.0">'
                '<file id="Acme.FormLangResourceKind"><unit id="A"><segment>'
                '<source>{0} items</source><target state="translated">items</target>'
                '</segment></unit></file></xliff>', encoding="utf-8")
            errors = lint_xliff.lint_file(path, language, False, Counter())
        self.assertTrue(any("placeholders differ" in e for e in errors), errors)


class PackageValidationTests(unittest.TestCase):
    logo = (lp.REPO_ROOT / "resources" / "logo.png").read_bytes()

    def build(self, entries):
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as archive:
            for name, content in entries.items():
                archive.writestr(name, content)
        buffer.seek(0)
        return zipfile.ZipFile(buffer)

    def test_package_icon_must_reference_the_repository_logo(self):
        package = {"id": "AtomUI.I18n.JaJP"}
        for icon, content, expected in (
            ("logo.png", self.logo, []),
            ("wrong.png", self.logo, ["AtomUI.I18n.JaJP: nuspec icon must be logo.png"]),
            ("logo.png", b"wrong image", ["AtomUI.I18n.JaJP: logo.png differs from resources/logo.png"]),
        ):
            with self.subTest(icon=icon, size=len(content)):
                nuspec = (f"<package><metadata><id>{package['id']}</id><version>1.0.0</version>"
                          f"<icon>{icon}</icon></metadata></package>")
                errors = []
                with self.build({"AtomUI.I18n.JaJP.nuspec": nuspec, "LICENSE": "", "README.nuget.md": "",
                                 "logo.png": content}) as archive:
                    vn.check_common(archive, package, "1.0.0", errors)
                self.assertEqual(errors, expected)

    def test_aggregate_with_payload_is_rejected(self):
        package = next(p for p in lp.package_plan() if p["id"] == "AtomUI.I18n.JaJP")
        deps = "".join(f'<dependency id="{d}" version="[1.0.0]" />' for d in package["dependencies"])
        nuspec = (f"<package><metadata><id>AtomUI.I18n.JaJP</id><version>1.0.0</version>"
                  f"<icon>logo.png</icon><dependencies>{deps}</dependencies></metadata></package>")
        archive = self.build({"AtomUI.I18n.JaJP.nuspec": nuspec, "LICENSE": "", "README.nuget.md": "",
                              "logo.png": self.logo, "lib/netstandard2.0/Evil.dll": ""})
        errors = []
        vn.check_aggregate(archive, package, "1.0.0", errors)
        self.assertEqual(errors, ["AtomUI.I18n.JaJP: an aggregate package must not contain lib/netstandard2.0/Evil.dll"])

    def test_module_with_dependency_is_rejected(self):
        package = next(p for p in lp.package_plan() if p["id"] == "AtomUI.Controls.I18n.JaJP")
        nuspec = ("<package><metadata><id>AtomUI.Controls.I18n.JaJP</id><version>1.0.0</version>"
                  "<icon>logo.png</icon><dependencies>"
                  '<dependency id="AtomUI.Controls" version="1.0.0" /></dependencies></metadata></package>')
        archive = self.build({"AtomUI.Controls.I18n.JaJP.nuspec": nuspec, "LICENSE": "", "README.nuget.md": "",
                              "logo.png": self.logo})
        errors = []
        vn.check_module(archive, package, "1.0.0", errors)
        self.assertIn("AtomUI.Controls.I18n.JaJP: a module package must not declare dependencies", errors)


if __name__ == "__main__":
    unittest.main()


class ReleaseStatusTests(unittest.TestCase):
    def test_only_full_git_commit_ids_are_accepted(self):
        import release_status
        for commit in ("ab" * 20, "cd" * 32):
            self.assertTrue(release_status.is_full_commit_id(commit))
        for commit in ("abc1234", "a" * 41, "a" * 63, "g" * 64):
            self.assertFalse(release_status.is_full_commit_id(commit))

    def status(self, gate, state="success", actor=7, digest="ab"):
        return {"context": f"atomui/i18n/1/2/{gate}", "state": state, "creator": {"id": actor},
                "description": f"sha256:{digest}"}

    def test_reports_missing_gates(self):
        import release_status
        pages = [[self.status("G1"), self.status("G4")]]
        self.assertEqual(release_status.missing_gates(pages, "atomui/i18n/1/2/", "7", "ab"), ["G5", "G6"])

    def test_latest_status_wins_and_failures_block(self):
        import release_status
        pages = [[self.status("G1", "failure"), self.status("G1")]]
        with self.assertRaises(ValueError):
            release_status.missing_gates(pages, "atomui/i18n/1/2/", "7", "ab")

    def test_api_gates_do_not_apply(self):
        import release_status
        with self.assertRaises(ValueError):
            release_status.missing_gates([[self.status("G2")]], "atomui/i18n/1/2/", "7", "ab")

    def test_other_actor_or_digest_is_rejected(self):
        import release_status
        with self.assertRaises(ValueError):
            release_status.missing_gates([[self.status("G1", actor=8)]], "atomui/i18n/1/2/", "7", "ab")
