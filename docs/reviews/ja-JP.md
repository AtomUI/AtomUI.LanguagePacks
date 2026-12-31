# Japanese (ja-JP) translation review

Language tag: `ja-JP` · Package suffix: `JaJP` · Text direction: left-to-right

## Review status

- 2026-12-21: AI-generated first translation of all units, state `translated`. Not reviewed by a native speaker.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- Promote a unit to `final` only after human review. The release workflow requires every unit to be `final`.

## Glossary and decisions

| English | ja-JP | Note |
|---|---|---|
| Cancel / OK | キャンセル / OK | Ant Design ja_JP convention. |
| (optional) / (required) | （任意） / （必須） | Full-width parentheses. |
| Year suffix | 年 | Appended after the year number, as in Ant Design `YYYY年`. |
| Total ${Total} items | 合計 ${Total} 件 | `件` is the counter for records. |
| item / items (Transfer) | 項目 / 項目 | Japanese has no plural; both units share one form. |
| Form messages | {0}は必須です。 | `{0}` is the field label; check particle use with real labels. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (translated 114).

## Checklist

### AtomUI.Controls.I18n.JaJP

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | キャンセル | translated |
| Clear | Clear | クリア | translated |
| Close | Close | 閉じる | translated |
| Delete | Delete | 削除 | translated |
| Edit | Edit | 編集 | translated |
| HidePassword | Hide password | パスワードを非表示 | translated |
| Loading | Loading | 読み込み中 | translated |
| NoData | No data | データがありません | translated |
| Ok | Ok | OK | translated |
| Optional | (optional) | （任意） | translated |
| OtpInvalid | Invalid code | コードが正しくありません | translated |
| OtpPosition | Position {0} of {1} | 全{1}文字のうち{0}文字目 | translated |
| Required | (required) | （必須） | translated |
| Reset | Reset | リセット | translated |
| Save | Save | 保存 | translated |
| ShowPassword | Show password | パスワードを表示 | translated |
| Submit | Submit | 送信 | translated |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0}は必須です。 | translated |
| InvalidEmail | Enter a valid email address for {0}. | {0}に有効なメールアドレスを入力してください。 | translated |
| InvalidLength | {0} must be between {1} and {2} characters. | {0}は{1}～{2}文字で入力してください。 | translated |
| InvalidRange | {0} must be between {1} and {2}. | {0}は{1}～{2}の範囲で入力してください。 | translated |
| InvalidUrl | Enter a valid URL for {0}. | {0}に有効な URL を入力してください。 | translated |
| InvalidValue | Enter a valid value for {0}. | {0}に有効な値を入力してください。 | translated |

### AtomUI.Desktop.Controls.I18n.JaJP

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | 減らす | translated |
| Increase | Increase | 増やす | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | 月 | translated |
| Week | Week | 週 | translated |
| Year | Year | 年 | translated |
| YearSuffix | `(empty string)` | 年 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | 形式と範囲に合った日付を入力してください。 | translated |
| Now | Now | 現在 | translated |
| Today | Today | 今日 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | 月または年を選択 | translated |
| NextPage | Next page | 次のページ | translated |
| NextPeriod | Next period | 次の期間 | translated |
| PreviousPage | Previous page | 前のページ | translated |
| PreviousPeriod | Previous period | 前の期間 | translated |
| Today | Today | 今日 | translated |
| Week | Week | 週 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | 中止 | translated |
| Apply | Apply | 適用 | translated |
| Cancel | Cancel | キャンセル | translated |
| Close | Close | 閉じる | translated |
| Discard | Discard | 破棄 | translated |
| Help | Help | ヘルプ | translated |
| Ignore | Ignore | 無視 | translated |
| No | No | いいえ | translated |
| NoToAll | No to All | すべていいえ | translated |
| Ok | OK | OK | translated |
| Open | Open | 開く | translated |
| Reload | Reload | 再読み込み | translated |
| Reset | Reset | リセット | translated |
| RestoreDefaults | Restore Defaults | 既定値に戻す | translated |
| Retry | Retry | 再試行 | translated |
| Save | Save | 保存 | translated |
| SaveAll | Save All | すべて保存 | translated |
| Yes | Yes | はい | translated |
| YesToAll | Yes to All | すべてはい | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | 画像を読み込めませんでした | translated |
| Preview | Preview | プレビュー | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | 検索 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | 移動 | translated |
| NextPageText | Next Page | 次のページ | translated |
| NextPagesTextFormat | Next {0} Pages | 次の {0} ページ | translated |
| PageText | Page | ページ | translated |
| PreviousPageText | Previous Page | 前のページ | translated |
| PreviousPagesTextFormat | Previous {0} Pages | 前の {0} ページ | translated |
| TotalInfoFormat | Total ${Total} items | 合計 ${Total} 件 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | QR コードの有効期限が切れました | translated |
| Refresh | Refresh | 更新 | translated |
| Scanned | Scanned | スキャン済み | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | タブを閉じる | translated |
| CloseAbove | Close Tabs Above | 上のタブを閉じる | translated |
| CloseAll | Close All Tabs | すべてのタブを閉じる | translated |
| CloseBelow | Close Tabs Below | 下のタブを閉じる | translated |
| CloseLeft | Close Tabs to the Left | 左側のタブを閉じる | translated |
| CloseOthers | Close Other Tabs | 他のタブを閉じる | translated |
| CloseRight | Close Tabs to the Right | 右側のタブを閉じる | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | 午前 | translated |
| InvalidTime | Enter a time that matches the format, step and limits. | 形式、間隔、範囲に合った時刻を入力してください。 | translated |
| Now | Now | 現在 | translated |
| PMText | PM | 午後 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | 完了 | translated |
| Next | Next | 次へ | translated |
| Previous | Previous | 前へ | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | すべての選択を解除 | translated |
| InvertSelectCurrentPage | invert current page | 現在のページの選択を反転 | translated |
| Item | item | 項目 | translated |
| Items | items | 項目 | translated |
| RemoveAll | remove all data | すべて削除 | translated |
| RemoveCurrentPage | remove current page | 現在のページを削除 | translated |
| SelectAll | select all data | すべて選択 | translated |
| SelectCurrentPage | select current page | 現在のページを選択 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | ファイルをダウンロード | translated |
| DragUploadHead | Click or drag file to this area to upload | ここをクリックするか、ファイルをドラッグしてアップロード | translated |
| Preview | Preview file | ファイルをプレビュー | translated |
| Queued | Queued... | 待機中... | translated |
| Ready | Waiting to upload | アップロード待ち | translated |
| Rejected | Not accepted | 受け付けられません | translated |
| Remove | Remove file | ファイルを削除 | translated |
| Retry | Retry upload | アップロードを再試行 | translated |
| SourceReleased | Select the file again to upload it. | アップロードするには、ファイルをもう一度選択してください。 | translated |
| UploadFailed | Upload failed | アップロードに失敗しました | translated |
| Uploading | Uploading... | アップロード中... | translated |

### AtomUI.Desktop.Controls.DataGrid.I18n.JaJP

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | クリックで昇順に並べ替え | translated |
| CancelConfirmText | Sure to cancel? | キャンセルしてもよろしいですか？ | translated |
| CancelTooltip | Click to cancel sorting | クリックで並べ替えを解除 | translated |
| DeleteConfirmText | Sure to delete? | 削除してもよろしいですか？ | translated |
| DescendTooltip | Click to sort descending | クリックで降順に並べ替え | translated |
| Operating | Operation in progress, please wait. | 処理中です。しばらくお待ちください。 | translated |
| SelectAllFilterItems | Select all items | すべての項目を選択 | translated |

### AtomUI.Desktop.Controls.ColorPicker.I18n.JaJP

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | キャンセル | translated |
| Confirm | Confirm | 確定 | translated |
| EmptyColorText | Transparent | 透明 | translated |
