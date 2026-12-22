# AtomUI Language Packs

[简体中文](README.zh-CN.md)

Official static language packs for [AtomUI](https://github.com/AtomUI/AtomUI). Each language ships as XLIFF 2.1
NuGet packages that the AtomUI Generator compiles into the consuming application. The packages contain no runtime
assembly and depend on no AtomUI runtime package.

AtomUI itself ships `en-US`, `zh-CN` and `zh-TW` inside its component packages and publishes `pt-BR` from the
AtomUI repository. This repository publishes the following languages:

| Language | Tag | Aggregate package |
|---|---|---|
| Japanese | `ja-JP` | `AtomUI.I18n.JaJP` |
| Korean | `ko-KR` | `AtomUI.I18n.KoKR` |
| German | `de-DE` | `AtomUI.I18n.DeDE` |
| French | `fr-FR` | `AtomUI.I18n.FrFR` |
| Spanish (Spain) | `es-ES` | `AtomUI.I18n.EsES` |
| Russian | `ru-RU` | `AtomUI.I18n.RuRU` |
| Italian | `it-IT` | `AtomUI.I18n.ItIT` |
| Arabic (Saudi Arabia) | `ar-SA` | `AtomUI.I18n.ArSA` |
| Turkish | `tr-TR` | `AtomUI.I18n.TrTR` |
| Vietnamese | `vi-VN` | `AtomUI.I18n.ViVN` |

Every aggregate depends exactly on four module packages of the same language and version:
`AtomUI.Controls.I18n.<Suffix>`, `AtomUI.Desktop.Controls.I18n.<Suffix>`,
`AtomUI.Desktop.Controls.DataGrid.I18n.<Suffix>` and `AtomUI.Desktop.Controls.ColorPicker.I18n.<Suffix>`.

## Using a language pack

```xml
<PackageReference Include="AtomUI.Desktop.Controls" Version="$(AtomUIVersion)" />
<PackageReference Include="AtomUI.I18n.JaJP" Version="$(AtomUIVersion)" />
```

```csharp
builder.UseLanguages(LanguageTags.EnUS, [LanguageTags.EnUS, LanguageTags.JaJP]);
```

A language pack version always equals the AtomUI version it translates. Translations of modules that the
application does not reference stay dormant.

## Repository

| Path | Content |
|---|---|
| `build/Versions.props` | `AtomUIVersion`: the latest AtomUI version published on nuget.org |
| `src/<tag>/` | Four module projects with `Localization/**/<tag>.xlf` and one aggregate project |
| `scripts/` | Package registry, version check, XLIFF lint, package validation, consumer acceptance |
| `tests/fixtures/Consumer` | Headless AtomUI application used by the consumer acceptance |
| `docs/reviews/<tag>.md` | Glossary, review log and review checklist of each language |
| `docs/engineering/` | Maintenance workflow and NuGet trusted publishing |

```bash
python scripts/lint_xliff.py --summary
```

```bash
dotnet build AtomUI.LanguagePacks.slnx -c Release
```

See [docs/engineering/workflow.md](docs/engineering/workflow.md) and
[docs/engineering/release.md](docs/engineering/release.md).

## License

[LGPL-3.0](LICENSE), the same as AtomUI.
