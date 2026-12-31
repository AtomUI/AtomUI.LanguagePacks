# Japanese (ja-JP) translation review

Language tag: `ja-JP` · Package suffix: `JaJP` · Text direction: left-to-right

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | ja-JP | Note |
|---|---|---|
| Cancel / OK | キャンセル / OK | Ant Design ja_JP convention. |
| (optional) / (required) | （任意） / （必須） | Full-width parentheses. |
| Year suffix | 年 | Appended after the year number, as in Ant Design `YYYY年`. |
| Total ${Total} items | 合計 ${Total} 件 | `件` is the counter for records. |
| item / items (Transfer) | 項目 / 項目 | Japanese has no plural; both units share one form. |
| Form messages | {0}は必須です。 | `{0}` is the field label; check particle use with real labels. |
| Remove current page | このページの項目を取り除く | Transfer removes items on the current page from the target list. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.JaJP

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | キャンセル | final |
| Clear | Clear | クリア | final |
| Close | Close | 閉じる | final |
| Delete | Delete | 削除 | final |
| Edit | Edit | 編集 | final |
| HidePassword | Hide password | パスワードを非表示 | final |
| Loading | Loading | 読み込み中 | final |
| NoData | No data | データがありません | final |
| Ok | Ok | OK | final |
| Optional | (optional) | （任意） | final |
| OtpInvalid | Invalid code | コードが正しくありません | final |
| OtpPosition | Position {0} of {1} | 全{1}文字のうち{0}文字目 | final |
| Required | (required) | （必須） | final |
| Reset | Reset | リセット | final |
| Save | Save | 保存 | final |
| ShowPassword | Show password | パスワードを表示 | final |
| Submit | Submit | 送信 | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0}は必須です。 | final |
| InvalidEmail | Enter a valid email address for {0}. | {0}に有効なメールアドレスを入力してください。 | final |
| InvalidLength | {0} must be between {1} and {2} characters. | {0}は{1}～{2}文字で入力してください。 | final |
| InvalidRange | {0} must be between {1} and {2}. | {0}は{1}～{2}の範囲で入力してください。 | final |
| InvalidUrl | Enter a valid URL for {0}. | {0}に有効な URL を入力してください。 | final |
| InvalidValue | Enter a valid value for {0}. | {0}に有効な値を入力してください。 | final |

### AtomUI.Desktop.Controls.I18n.JaJP

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | 減らす | final |
| Increase | Increase | 増やす | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | 月 | final |
| Week | Week | 週 | final |
| Year | Year | 年 | final |
| YearSuffix | `(empty string)` | 年 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | 形式と範囲に合った日付を入力してください。 | final |
| Now | Now | 現在 | final |
| Today | Today | 今日 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | 月または年を選択 | final |
| NextPage | Next page | 次のページ | final |
| NextPeriod | Next period | 次の期間 | final |
| PreviousPage | Previous page | 前のページ | final |
| PreviousPeriod | Previous period | 前の期間 | final |
| Today | Today | 今日 | final |
| Week | Week | 週 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | 中止 | final |
| Apply | Apply | 適用 | final |
| Cancel | Cancel | キャンセル | final |
| Close | Close | 閉じる | final |
| Discard | Discard | 破棄 | final |
| Help | Help | ヘルプ | final |
| Ignore | Ignore | 無視 | final |
| No | No | いいえ | final |
| NoToAll | No to All | すべてに「いいえ」 | final |
| Ok | OK | OK | final |
| Open | Open | 開く | final |
| Reload | Reload | 再読み込み | final |
| Reset | Reset | リセット | final |
| RestoreDefaults | Restore Defaults | 既定値に戻す | final |
| Retry | Retry | 再試行 | final |
| Save | Save | 保存 | final |
| SaveAll | Save All | すべて保存 | final |
| Yes | Yes | はい | final |
| YesToAll | Yes to All | すべてに「はい」 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | 画像を読み込めませんでした | final |
| Preview | Preview | プレビュー | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | 検索 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | 移動 | final |
| NextPageText | Next Page | 次のページ | final |
| NextPagesTextFormat | Next {0} Pages | {0} ページ進む | final |
| PageText | Page | ページ | final |
| PreviousPageText | Previous Page | 前のページ | final |
| PreviousPagesTextFormat | Previous {0} Pages | {0} ページ戻る | final |
| TotalInfoFormat | Total ${Total} items | 合計 ${Total} 件 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | QR コードの有効期限が切れました | final |
| Refresh | Refresh | 更新 | final |
| Scanned | Scanned | スキャン済み | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | タブを閉じる | final |
| CloseAbove | Close Tabs Above | 上のタブを閉じる | final |
| CloseAll | Close All Tabs | すべてのタブを閉じる | final |
| CloseBelow | Close Tabs Below | 下のタブを閉じる | final |
| CloseLeft | Close Tabs to the Left | 左側のタブを閉じる | final |
| CloseOthers | Close Other Tabs | 他のタブを閉じる | final |
| CloseRight | Close Tabs to the Right | 右側のタブを閉じる | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | 午前 | final |
| InvalidTime | Enter a time that matches the format, step and limits. | 形式、間隔、範囲に合った時刻を入力してください。 | final |
| Now | Now | 現在 | final |
| PMText | PM | 午後 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | 完了 | final |
| Next | Next | 次へ | final |
| Previous | Previous | 前へ | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | すべての選択を解除 | final |
| InvertSelectCurrentPage | invert current page | このページの選択を反転 | final |
| Item | item | 項目 | final |
| Items | items | 項目 | final |
| RemoveAll | remove all data | すべての項目を取り除く | final |
| RemoveCurrentPage | remove current page | このページの項目を取り除く | final |
| SelectAll | select all data | すべて選択 | final |
| SelectCurrentPage | select current page | このページの項目をすべて選択 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | ファイルをダウンロード | final |
| DragUploadHead | Click or drag file to this area to upload | クリックするか、ここにファイルをドラッグしてアップロードしてください。 | final |
| Preview | Preview file | ファイルをプレビュー | final |
| Queued | Queued... | 順番待ち… | final |
| Ready | Waiting to upload | アップロード待ち | final |
| Rejected | Not accepted | 受け付けられません | final |
| Remove | Remove file | ファイルを一覧から削除 | final |
| Retry | Retry upload | アップロードを再試行 | final |
| SourceReleased | Select the file again to upload it. | アップロードするには、ファイルをもう一度選択してください。 | final |
| UploadFailed | Upload failed | アップロードに失敗しました | final |
| Uploading | Uploading... | アップロード中… | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.JaJP

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | クリックで昇順に並べ替え | final |
| CancelConfirmText | Sure to cancel? | キャンセルしてもよろしいですか？ | final |
| CancelTooltip | Click to cancel sorting | クリックで並べ替えを解除 | final |
| DeleteConfirmText | Sure to delete? | 削除してもよろしいですか？ | final |
| DescendTooltip | Click to sort descending | クリックで降順に並べ替え | final |
| Operating | Operation in progress, please wait. | 処理中です。しばらくお待ちください。 | final |
| SelectAllFilterItems | Select all items | すべての項目を選択 | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.JaJP

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | キャンセル | final |
| Confirm | Confirm | 確定 | final |
| EmptyColorText | Transparent | 透明 | final |
