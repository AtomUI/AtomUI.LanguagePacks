# 语言包维护流程

本文说明本库的依赖原则、工程结构、翻译审校和本地验证。发布与 NuGet 可信发布见 [release.md](release.md)。

## 依赖原则

- 本库只在制作期依赖 AtomUI，且只依赖 nuget.org 上已发布的包，不引用 AtomUI 源码仓库。
- `build/Versions.props` 的 `AtomUIVersion` 必须等于 nuget.org 上 AtomUI 的最新已上架版本（按 SemVer 2.0，含预览版）。
  `AtomUI.Generator` 和四个组件包的最新版本必须一致。
- `Directory.Packages.props` 以 `[$(AtomUIVersion)]` 精确锁定上述包，禁止 `VersionOverride`，工程内不得写版本。
- 语言包版本等于 `AtomUIVersion`，不使用修订号。只改译文的修正随下一个 AtomUI 版本发布。
- 产出的包不依赖 AtomUI：模块包 `IncludeBuildOutput=false`、`SuppressDependenciesWhenPacking=true`；聚合包只精确依赖
  同语言同版本的模块包。
- 根目录 `nuget.config` 只保留 nuget.org。

`scripts/check_atomui_version.py` 检查以上规则。PR CI 只给 warning；发布 workflow 在构建前和推送前各检查一次，
不一致即失败。

## 工程结构

`scripts/language_packs.py` 是语言、模块和包清单的唯一来源。新增语言或模块时先改这里，再运行：

```bash
python scripts/language_packs.py scaffold
```

它只创建缺失的工程文件并重写 `AtomUI.LanguagePacks.slnx`，不会改动已有 XLIFF。

模块工程只声明 `Description`、`AtomUIBuildLanguagePackage`、`AtomUILanguageTag`、`AtomUILanguageModuleId` 和一个
`PrivateAssets="all"` 的组件包引用。公共属性来自 `build/LanguagePack.props`，Generator 引用来自
`build/LanguagePacks.Repository.targets`。组件包引用使打包得到 `Verified` 契约；缺少引用时构建直接报错。

聚合工程只声明 `AtomUILanguagePackAggregateSuffix`，依赖图由共享的 `build/LanguagePack.Aggregate.nuspec` 决定。

## AtomUI 升级后的同步

1. 把 `build/Versions.props` 的 `AtomUIVersion` 改为新版本（`AvaloniaVersion` 同步为该版本依赖的 Avalonia）。
2. 运行 `python scripts/check_atomui_version.py`，确认是最新版本。
3. 如果新版本新增了拥有 Catalog 的模块，先在 `language_packs.py` 和聚合 nuspec 中加入该模块，再 `scaffold`。
4. 对每个模块工程执行导出合并：

   ```bash
   dotnet msbuild -t:AtomUIExportLanguageTemplates -p:AtomUITargetLanguage=<tag>
   ```

   新增条目为 `initial`；源文变化的条目保留旧译文并回到 `initial`；删除的条目保留为 `translate="no"`。
   不要手工修改 `source` 或指纹。导出路径由组件包的 `en-US.xlf` 位置决定，不要移动文件。
5. 翻译新增和变化的条目，运行 `python scripts/review_report.py` 更新待审清单，按下节审校。

## 翻译与审校

- 只维护 `target`、状态和备注，保留 `file id`、`unit id` 与源文。占位符 `{0}`、`${Total}` 必须原样保留。
- 初稿状态为 `translated`。`dotnet build` 接受初稿；`dotnet pack` 由 AtomUI 固定要求 `final`。
- 人工审校通过后，用脚本提升状态并在 `docs/reviews/<tag>.md` 的 Review log 中登记：

  ```bash
  python scripts/promote_final.py --language ja-JP
  ```

  可用 `--catalog` 和 `--key` 只提升部分条目。不得批量提升未审校的条目。
- 每种语言的术语决定写在 `docs/reviews/<tag>.md` 的 Glossary 中，待审清单由 `review_report.py` 生成，CI 会检查它是否最新。

## 本地验证

```bash
python -m unittest discover -s scripts/tests -v
```

```bash
python scripts/lint_xliff.py --summary
```

```bash
dotnet build AtomUI.LanguagePacks.slnx -c Release
```

全部条目达到 `final` 后，可在本地完整演练发布前的检查：

```bash
dotnet pack AtomUI.LanguagePacks.slnx -c Release
```

```bash
python scripts/validate_nupkg.py --packages .artifacts/Nuget/Release
```

```bash
python scripts/run_consumer_acceptance.py --packages .artifacts/Nuget/Release
```

消费验收把 `tests/fixtures/Consumer` 复制到仓库外，用独立 feed 和独立包缓存还原候选包，并核对还原的包与候选文件逐字节一致。
Full 变体引用全部模块、全部聚合包和一个重复的模块包；Minimal 变体只引用 `AtomUI.Desktop.Controls`，DataGrid 和
ColorPicker 的译文保持 dormant，其程序集不得进入输出。运行时逐条断言 en-US → 各语言 → en-US 的 `ILocalizer.Get`、
带复合占位符条目的 `ILocalizer.Format`、`LanguageState.TextDirection` 与应用 `FlowDirection`（ar-SA 为 RTL）。
