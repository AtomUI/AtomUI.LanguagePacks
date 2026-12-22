# 发布与 NuGet 可信发布

[发布 workflow](../../.github/workflows/release-nuget-packages.yml) 是本库向 nuget.org 推送语言包的唯一入口，
结构与 AtomUI 主仓的 `release-nuget-packages.yml` 一致：一次运行产出一份不可变产物，经发起人登记门禁回执后，
由绑定 `production` 环境的独立 Job 通过 GitHub OIDC 换取临时 NuGet 凭据推送。仓库不保存 `NUGET_API_KEY`。

## 发布前提

- `AtomUIVersion` 是 nuget.org 上的最新 AtomUI 版本，且本库该版本的包尚未发布。
- 全部条目为 `final`，每种语言的 Review log 已登记审校。
- `release/6.0` 上待发布提交的 CI 通过。手动运行工作流时，在 **Use workflow from** 中选择 `release/6.0`。

## Job 结构

| Job | 作用 |
|---|---|
| `CheckAtomUIVersion` | 正式发布时限定仓库 `AtomUI/AtomUI.LanguagePacks`、分支 `release/6.0`，`TargetRef` 只能是 `release/6.0` 或本次运行的提交。运行 `check_atomui_version.py --require-unpublished`；重跑时允许已存在的版本，由推送 Job 比对内容。 |
| `BuildLanguagePacks` | 运行工具测试和 `lint_xliff.py --require-final`，以独立包缓存打包，`validate_nupkg.py` 校验 50 个包并写出 `release-manifest.json`（提交、版本、`atomui.version`、各包 SHA-256），推本地 feed 验证后上传产物。 |
| `VerifyConsumers` | 在 Ubuntu、Windows、macOS 上下载同一产物，核对清单摘要，运行 Full 和 Minimal 消费验收。 |
| `VerifyReleaseGates` | 只读检查发起人在源码提交上登记的 G1、G4、G5、G6 回执。 |
| `PublishLanguagePacks` | 仅在 `PublishToNuget=true` 且门禁通过时运行；绑定 `production` 环境，只有该 Job 拥有 `id-token: write`。再次检查 AtomUI 最新版本，复核清单、提交、包集合、文件哈希与目标版本状态，然后用 `NuGet/login` 换取临时凭据，先推模块包再推聚合包，最后逐包确认可下载。 |

## 质量门禁与回执

语言包没有 C# API，AtomUI 的 G2（版本兼容性）和 G3（公共 API 质量）不适用。

| 门禁 | 本库的含义 | 证据 |
|---|---|---|
| G1 工程质量 | 全部条目 `final` 且已登记审校；工具测试和构建通过 | `BuildLanguagePacks` 日志、`docs/reviews/*.md` |
| G4 NuGet 包完整性 | 包集合、内容、`Verified` 契约与聚合依赖正确 | `validate_nupkg.py` 输出、产物清单 |
| G5 独立消费者 | 仅用候选包的标准应用能还原、构建并切换全部语言 | `VerifyConsumers` 日志 |
| G6 部署兼容性 | 三个平台的消费验收均通过 | `VerifyConsumers` 矩阵 |

发起人下载 `NuGetPackages-<尝试编号>`，复核后在构建 Job 输出的 `source_commit` 上逐项登记 commit status：

| 字段 | 值 |
|---|---|
| `context` | `atomui/i18n/<run_id>/<artifact_id>/G1`、`G4`、`G5`、`G6` |
| `description` | `sha256:` 后接 `release-manifest.json` 原始字节的小写 SHA-256 |
| `state` | 通过为 `success`，失败为 `failure`。缺项不得登记成功 |

```bash
gh api repos/AtomUI/AtomUI.LanguagePacks/statuses/<source_commit> -f state=success -f context=atomui/i18n/<run_id>/<artifact_id>/G1 -f description=sha256:<manifest_sha256>
```

`VerifyReleaseGates` 只认同一发起人、同一清单摘要的最新状态，最多等待 45 分钟。重新构建会产生新的产物 ID，必须重新验收。

## 信任策略

本仓库使用独立的 [NuGet 可信发布策略](https://www.nuget.org/account/trustedpublishing) `AtomUI.LanguagePacks NuGet release`。

| 配置项 | 值 |
|---|---|
| GitHub 仓库所有者 | `AtomUI` |
| GitHub 仓库 | `AtomUI.LanguagePacks` |
| Workflow File | `release-nuget-packages.yml` |
| GitHub Environment | `production` |
| NuGet 包所有者和登录账号 | `chinware` |
| Scopes | **Push new packages and package versions** |

`production` 仅允许 `release/6.0` 分支部署。NuGet 的 **Glob Patterns and Packages** 字段上限为 1,000 个字符。
每个模块和聚合包各用一条规则，通配符仅放在语言后缀的位置。

```text
AtomUI.I18n.*
AtomUI.Controls.I18n.*
AtomUI.Desktop.Controls.I18n.*
AtomUI.Desktop.Controls.DataGrid.I18n.*
AtomUI.Desktop.Controls.ColorPicker.I18n.*
```

新增语言无需修改 NuGet 策略。增删模块时，运行 `python scripts/language_packs.py list` 核对并更新对应的包前缀。

这些规则也匹配主仓维护的 `PtBR` 等保留语言包。发布流程通过
[`validate_registry()`](../../scripts/language_packs.py) 拒绝清单中的保留语言，
并由 [`validate_nupkg.py`](../../scripts/validate_nupkg.py) 拒绝清单外的包。

如果策略显示 7 天待激活，在首次获准的发布窗口内使用。若窗口已过期，可在 NuGet 上
[重启激活窗口](https://learn.microsoft.com/en-us/nuget/nuget-org/trusted-publishing#policies-pending-full-activation)。
推送成功后确认状态为 `Active`。

## 切换验收与失败重试

1. 以 `PublishToNuget=false` 运行一次，核对完整包清单和产物，确认推送 Job 跳过；验证从其他 ref 发起的发布和指向其他
   提交的 `TargetRef` 都被拒绝。
2. 首次正式发布前逐个确认目标包 ID 和版本尚未发布；推送后按清单逐个确认可下载，记录运行和提交。
3. 部分推送失败时重跑同一次运行的推送 Job，复用原产物。推送 Job 比对已公开包与原产物的内容（允许 nuget.org 附加的
   仓库签名），只补推缺失包。已存在的同版本包若内容不同，按前向修复处理：语言包版本跟随 AtomUI，修正随下一个
   AtomUI 版本发布。

## 发布节奏

语言包源文指纹绑定 AtomUI 组件版本。AtomUI 发布新版后，应用在新版 AtomUI 上引用旧版语言包会构建失败，因此每次
AtomUI 发布后都应尽快同步、审校并发布同版本语言包。
