# Turkish (tr-TR) translation review

Language tag: `tr-TR` · Package suffix: `TrTR` · Text direction: left-to-right

## Review status

- 2026-12-21: AI-generated first translation of all units, state `translated`. Not reviewed by a native speaker.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- Promote a unit to `final` only after human review. The release workflow requires every unit to be `final`.

## Glossary and decisions

| English | tr-TR | Note |
|---|---|---|
| item / items | öğe / öğe | Turkish uses the singular after a number. |
| AM / PM | ÖÖ / ÖS | CLDR tr markers. |
| Casing | İ / ı | Dotted and dotless i are distinct letters; check any upper-casing in templates. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (translated 114).

## Checklist

### AtomUI.Controls.I18n.TrTR

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | İptal | translated |
| Clear | Clear | Temizle | translated |
| Close | Close | Kapat | translated |
| Delete | Delete | Sil | translated |
| Edit | Edit | Düzenle | translated |
| HidePassword | Hide password | Parolayı gizle | translated |
| Loading | Loading | Yükleniyor | translated |
| NoData | No data | Veri yok | translated |
| Ok | Ok | Tamam | translated |
| Optional | (optional) | (isteğe bağlı) | translated |
| OtpInvalid | Invalid code | Geçersiz kod | translated |
| OtpPosition | Position {0} of {1} | Konum {0} / {1} | translated |
| Required | (required) | (zorunlu) | translated |
| Reset | Reset | Sıfırla | translated |
| Save | Save | Kaydet | translated |
| ShowPassword | Show password | Parolayı göster | translated |
| Submit | Submit | Gönder | translated |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0} alanı zorunludur. | translated |
| InvalidEmail | Enter a valid email address for {0}. | {0} için geçerli bir e-posta adresi girin. | translated |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} alanı {1} ile {2} karakter arasında olmalıdır. | translated |
| InvalidRange | {0} must be between {1} and {2}. | {0} alanı {1} ile {2} arasında olmalıdır. | translated |
| InvalidUrl | Enter a valid URL for {0}. | {0} için geçerli bir URL girin. | translated |
| InvalidValue | Enter a valid value for {0}. | {0} için geçerli bir değer girin. | translated |

### AtomUI.Desktop.Controls.I18n.TrTR

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Azalt | translated |
| Increase | Increase | Artır | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Ay | translated |
| Week | Week | Hafta | translated |
| Year | Year | Yıl | translated |
| YearSuffix | `(empty string)` | `(empty string)` | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Biçime ve sınırlara uygun bir tarih girin. | translated |
| Now | Now | Şimdi | translated |
| Today | Today | Bugün | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Ay veya yıl seçin | translated |
| NextPage | Next page | Sonraki sayfa | translated |
| NextPeriod | Next period | Sonraki dönem | translated |
| PreviousPage | Previous page | Önceki sayfa | translated |
| PreviousPeriod | Previous period | Önceki dönem | translated |
| Today | Today | Bugün | translated |
| Week | Week | Hafta | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Durdur | translated |
| Apply | Apply | Uygula | translated |
| Cancel | Cancel | İptal | translated |
| Close | Close | Kapat | translated |
| Discard | Discard | Vazgeç | translated |
| Help | Help | Yardım | translated |
| Ignore | Ignore | Yoksay | translated |
| No | No | Hayır | translated |
| NoToAll | No to All | Tümüne hayır | translated |
| Ok | OK | Tamam | translated |
| Open | Open | Aç | translated |
| Reload | Reload | Yeniden yükle | translated |
| Reset | Reset | Sıfırla | translated |
| RestoreDefaults | Restore Defaults | Varsayılanları geri yükle | translated |
| Retry | Retry | Yeniden dene | translated |
| Save | Save | Kaydet | translated |
| SaveAll | Save All | Tümünü kaydet | translated |
| Yes | Yes | Evet | translated |
| YesToAll | Yes to All | Tümüne evet | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Görsel yüklenemedi | translated |
| Preview | Preview | Önizleme | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Ara | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Git | translated |
| NextPageText | Next Page | Sonraki sayfa | translated |
| NextPagesTextFormat | Next {0} Pages | Sonraki {0} sayfa | translated |
| PageText | Page | Sayfa | translated |
| PreviousPageText | Previous Page | Önceki sayfa | translated |
| PreviousPagesTextFormat | Previous {0} Pages | Önceki {0} sayfa | translated |
| TotalInfoFormat | Total ${Total} items | Toplam ${Total} öğe | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | QR kodunun süresi doldu | translated |
| Refresh | Refresh | Yenile | translated |
| Scanned | Scanned | Tarandı | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Sekmeyi kapat | translated |
| CloseAbove | Close Tabs Above | Yukarıdaki sekmeleri kapat | translated |
| CloseAll | Close All Tabs | Tüm sekmeleri kapat | translated |
| CloseBelow | Close Tabs Below | Aşağıdaki sekmeleri kapat | translated |
| CloseLeft | Close Tabs to the Left | Soldaki sekmeleri kapat | translated |
| CloseOthers | Close Other Tabs | Diğer sekmeleri kapat | translated |
| CloseRight | Close Tabs to the Right | Sağdaki sekmeleri kapat | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | ÖÖ | translated |
| InvalidTime | Enter a time that matches the format, step and limits. | Biçime, adım aralığına ve sınırlara uygun bir saat girin. | translated |
| Now | Now | Şimdi | translated |
| PMText | PM | ÖS | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Bitir | translated |
| Next | Next | İleri | translated |
| Previous | Previous | Geri | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Tüm seçimi kaldır | translated |
| InvertSelectCurrentPage | invert current page | Geçerli sayfadaki seçimi tersine çevir | translated |
| Item | item | öğe | translated |
| Items | items | öğe | translated |
| RemoveAll | remove all data | Tümünü kaldır | translated |
| RemoveCurrentPage | remove current page | Geçerli sayfayı kaldır | translated |
| SelectAll | select all data | Tümünü seç | translated |
| SelectCurrentPage | select current page | Geçerli sayfayı seç | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Dosyayı indir | translated |
| DragUploadHead | Click or drag file to this area to upload | Yüklemek için tıklayın veya dosyayı bu alana sürükleyin | translated |
| Preview | Preview file | Dosyayı önizle | translated |
| Queued | Queued... | Sırada... | translated |
| Ready | Waiting to upload | Yükleme bekleniyor | translated |
| Rejected | Not accepted | Kabul edilmedi | translated |
| Remove | Remove file | Dosyayı kaldır | translated |
| Retry | Retry upload | Yüklemeyi yeniden dene | translated |
| SourceReleased | Select the file again to upload it. | Yüklemek için dosyayı yeniden seçin. | translated |
| UploadFailed | Upload failed | Yükleme başarısız | translated |
| Uploading | Uploading... | Yükleniyor... | translated |

### AtomUI.Desktop.Controls.DataGrid.I18n.TrTR

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Artan sıralama için tıklayın | translated |
| CancelConfirmText | Sure to cancel? | İptal etmek istediğinizden emin misiniz? | translated |
| CancelTooltip | Click to cancel sorting | Sıralamayı iptal etmek için tıklayın | translated |
| DeleteConfirmText | Sure to delete? | Silmek istediğinizden emin misiniz? | translated |
| DescendTooltip | Click to sort descending | Azalan sıralama için tıklayın | translated |
| Operating | Operation in progress, please wait. | İşlem sürüyor, lütfen bekleyin. | translated |
| SelectAllFilterItems | Select all items | Tüm öğeleri seç | translated |

### AtomUI.Desktop.Controls.ColorPicker.I18n.TrTR

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | İptal | translated |
| Confirm | Confirm | Onayla | translated |
| EmptyColorText | Transparent | Saydam | translated |
