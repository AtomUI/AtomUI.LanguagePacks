## AtomUI Language Packs

Official static translations for the AtomUI component system. Each package contains XLIFF 2.1 translations that the
AtomUI Generator compiles into your application at build time. Packages carry no runtime assembly and never load
language files at run time.

### Packages

- `AtomUI.I18n.<Language>`: the aggregate package for one language. It depends exactly on the four module packages of
  the same language and version, and carries no translations itself.
- `AtomUI.Controls.I18n.<Language>`, `AtomUI.Desktop.Controls.I18n.<Language>`,
  `AtomUI.Desktop.Controls.DataGrid.I18n.<Language>` and `AtomUI.Desktop.Controls.ColorPicker.I18n.<Language>`:
  module packages that carry the translations of one component module.

Available languages: `JaJP`, `KoKR`, `DeDE`, `FrFR`, `EsES`, `RuRU`, `ItIT`, `ArSA`, `TrTR`, `ViVN`.

### Usage

Reference the aggregate package with the same version as your AtomUI packages:

```xml
<PackageReference Include="AtomUI.Desktop.Controls" Version="$(AtomUIVersion)" />
<PackageReference Include="AtomUI.I18n.JaJP" Version="$(AtomUIVersion)" />
```

Declare the language in your existing `UseAtomUI` configuration:

```csharp
builder.UseLanguages(LanguageTags.EnUS, [LanguageTags.EnUS, LanguageTags.JaJP]);
```

Translations for modules that your application does not reference stay dormant and add no assemblies. Language pack
versions always equal the AtomUI version they translate; mixing versions fails the build.
