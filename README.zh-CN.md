# AtomUI 官方语言包

[English](README.md)

[AtomUI](https://github.com/AtomUI/AtomUI) 的官方静态语言包。每种语言以 XLIFF 2.1 NuGet 包发布，由消费应用的
AtomUI Generator 在构建期编译进应用。包内没有运行时程序集，也不依赖任何 AtomUI 运行时包。

AtomUI 组件包内置 `en-US`、`zh-CN`、`zh-TW`，`pt-BR` 由 AtomUI 主仓发布。本库发布以下语言：

| 语言 | 标签 | 聚合包 |
|---|---|---|
| 日语 | `ja-JP` | `AtomUI.I18n.JaJP` |
| 韩语 | `ko-KR` | `AtomUI.I18n.KoKR` |
| 德语 | `de-DE` | `AtomUI.I18n.DeDE` |
| 法语 | `fr-FR` | `AtomUI.I18n.FrFR` |
| 西班牙语（西班牙） | `es-ES` | `AtomUI.I18n.EsES` |
| 俄语 | `ru-RU` | `AtomUI.I18n.RuRU` |
| 意大利语 | `it-IT` | `AtomUI.I18n.ItIT` |
| 阿拉伯语（沙特） | `ar-SA` | `AtomUI.I18n.ArSA` |
| 土耳其语 | `tr-TR` | `AtomUI.I18n.TrTR` |
| 越南语 | `vi-VN` | `AtomUI.I18n.ViVN` |

每个聚合包精确依赖同语言、同版本的四个模块包：`AtomUI.Controls.I18n.<后缀>`、
`AtomUI.Desktop.Controls.I18n.<后缀>`、`AtomUI.Desktop.Controls.DataGrid.I18n.<后缀>` 和
`AtomUI.Desktop.Controls.ColorPicker.I18n.<后缀>`。

## 使用

```xml
<PackageReference Include="AtomUI.Desktop.Controls" Version="$(AtomUIVersion)" />
<PackageReference Include="AtomUI.I18n.JaJP" Version="$(AtomUIVersion)" />
```

```csharp
builder.UseLanguages(LanguageTags.EnUS, [LanguageTags.EnUS, LanguageTags.JaJP]);
```

语言包版本始终等于其翻译的 AtomUI 版本。应用未引用的模块，其译文保持 dormant。

## 仓库结构

| 路径 | 内容 |
|---|---|
| `build/Versions.props` | `AtomUIVersion`：nuget.org 上最新发布的 AtomUI 版本 |
| `src/<标签>/` | 四个模块工程（`Localization/**/<标签>.xlf`）和一个聚合工程 |
| `scripts/` | 包清单、版本校验、XLIFF 检查、包内容校验、消费验收 |
| `tests/fixtures/Consumer` | 消费验收使用的 Headless AtomUI 应用 |
| `docs/reviews/<标签>.md` | 各语言的术语表、审校记录和待审清单 |
| `docs/engineering/` | 维护流程与 NuGet 可信发布 |

```bash
python scripts/lint_xliff.py --summary
```

```bash
dotnet build AtomUI.LanguagePacks.slnx -c Release
```

详见 [维护流程](docs/engineering/workflow.md) 和 [发布流程](docs/engineering/release.md)。

## 许可证

与 AtomUI 相同，采用 [LGPL-3.0](LICENSE)。
