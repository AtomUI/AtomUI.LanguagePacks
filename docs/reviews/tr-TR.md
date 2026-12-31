# Turkish (tr-TR) translation review

Language tag: `tr-TR` · Package suffix: `TrTR` · Text direction: left-to-right

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | tr-TR | Note |
|---|---|---|
| item / items | öğe / öğe | Turkish uses the singular after a number. |
| AM / PM | ÖÖ / ÖS | CLDR tr markers. |
| Casing | İ / ı | Dotted and dotless i are distinct letters; check any upper-casing in templates. |
| Remove current page | Bu sayfadaki öğeleri kaldır | Transfer removes items on the current page from the target list. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.TrTR

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | İptal | final |
| Clear | Clear | Temizle | final |
| Close | Close | Kapat | final |
| Delete | Delete | Sil | final |
| Edit | Edit | Düzenle | final |
| HidePassword | Hide password | Parolayı gizle | final |
| Loading | Loading | Yükleniyor | final |
| NoData | No data | Veri yok | final |
| Ok | Ok | Tamam | final |
| Optional | (optional) | (isteğe bağlı) | final |
| OtpInvalid | Invalid code | Geçersiz kod | final |
| OtpPosition | Position {0} of {1} | {0}. karakter (toplam {1}) | final |
| Required | (required) | (zorunlu) | final |
| Reset | Reset | Sıfırla | final |
| Save | Save | Kaydet | final |
| ShowPassword | Show password | Parolayı göster | final |
| Submit | Submit | Gönder | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0} alanı zorunludur. | final |
| InvalidEmail | Enter a valid email address for {0}. | {0} için geçerli bir e-posta adresi girin. | final |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} alanındaki karakter sayısı {1} ile {2} arasında olmalıdır. | final |
| InvalidRange | {0} must be between {1} and {2}. | {0} alanının değeri {1} ile {2} arasında olmalıdır. | final |
| InvalidUrl | Enter a valid URL for {0}. | {0} için geçerli bir URL girin. | final |
| InvalidValue | Enter a valid value for {0}. | {0} için geçerli bir değer girin. | final |

### AtomUI.Desktop.Controls.I18n.TrTR

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Azalt | final |
| Increase | Increase | Artır | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Ay | final |
| Week | Week | Hafta | final |
| Year | Year | Yıl | final |
| YearSuffix | `(empty string)` | `(empty string)` | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Biçime ve sınırlara uygun bir tarih girin. | final |
| Now | Now | Şimdi | final |
| Today | Today | Bugün | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Ay veya yıl seçin | final |
| NextPage | Next page | Sonraki sayfa | final |
| NextPeriod | Next period | Sonraki dönem | final |
| PreviousPage | Previous page | Önceki sayfa | final |
| PreviousPeriod | Previous period | Önceki dönem | final |
| Today | Today | Bugün | final |
| Week | Week | Hafta | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Durdur | final |
| Apply | Apply | Uygula | final |
| Cancel | Cancel | İptal | final |
| Close | Close | Kapat | final |
| Discard | Discard | Değişiklikleri at | final |
| Help | Help | Yardım | final |
| Ignore | Ignore | Yok say | final |
| No | No | Hayır | final |
| NoToAll | No to All | Tümüne hayır | final |
| Ok | OK | Tamam | final |
| Open | Open | Aç | final |
| Reload | Reload | Yeniden yükle | final |
| Reset | Reset | Sıfırla | final |
| RestoreDefaults | Restore Defaults | Varsayılanları geri yükle | final |
| Retry | Retry | Yeniden dene | final |
| Save | Save | Kaydet | final |
| SaveAll | Save All | Tümünü kaydet | final |
| Yes | Yes | Evet | final |
| YesToAll | Yes to All | Tümüne evet | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Görsel yüklenemedi | final |
| Preview | Preview | Önizleme | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Ara | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Git | final |
| NextPageText | Next Page | Sonraki sayfa | final |
| NextPagesTextFormat | Next {0} Pages | Sonraki {0} sayfa | final |
| PageText | Page | Sayfa | final |
| PreviousPageText | Previous Page | Önceki sayfa | final |
| PreviousPagesTextFormat | Previous {0} Pages | Önceki {0} sayfa | final |
| TotalInfoFormat | Total ${Total} items | Toplam ${Total} öğe | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | QR kodunun süresi doldu | final |
| Refresh | Refresh | Yenile | final |
| Scanned | Scanned | Tarandı | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Sekmeyi kapat | final |
| CloseAbove | Close Tabs Above | Yukarıdaki sekmeleri kapat | final |
| CloseAll | Close All Tabs | Tüm sekmeleri kapat | final |
| CloseBelow | Close Tabs Below | Aşağıdaki sekmeleri kapat | final |
| CloseLeft | Close Tabs to the Left | Soldaki sekmeleri kapat | final |
| CloseOthers | Close Other Tabs | Diğer sekmeleri kapat | final |
| CloseRight | Close Tabs to the Right | Sağdaki sekmeleri kapat | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | ÖÖ | final |
| InvalidTime | Enter a time that matches the format, step and limits. | Biçime, adım aralığına ve sınırlara uygun bir saat girin. | final |
| Now | Now | Şimdi | final |
| PMText | PM | ÖS | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Bitir | final |
| Next | Next | İleri | final |
| Previous | Previous | Geri | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Tüm seçimleri kaldır | final |
| InvertSelectCurrentPage | invert current page | Geçerli sayfadaki seçimi tersine çevir | final |
| Item | item | öğe | final |
| Items | items | öğe | final |
| RemoveAll | remove all data | Tümünü kaldır | final |
| RemoveCurrentPage | remove current page | Bu sayfadaki öğeleri kaldır | final |
| SelectAll | select all data | Tümünü seç | final |
| SelectCurrentPage | select current page | Bu sayfadaki tüm öğeleri seç | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Dosyayı indir | final |
| DragUploadHead | Click or drag file to this area to upload | Dosya yüklemek için buraya tıklayın veya dosyayı bu alana sürükleyin. | final |
| Preview | Preview file | Dosyayı önizle | final |
| Queued | Queued... | Sırada… | final |
| Ready | Waiting to upload | Yükleme bekleniyor | final |
| Rejected | Not accepted | Kabul edilmedi | final |
| Remove | Remove file | Dosyayı kaldır | final |
| Retry | Retry upload | Yüklemeyi yeniden dene | final |
| SourceReleased | Select the file again to upload it. | Yüklemek için dosyayı yeniden seçin. | final |
| UploadFailed | Upload failed | Yükleme başarısız | final |
| Uploading | Uploading... | Dosya yükleniyor… | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.TrTR

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Artan düzende sıralamak için tıklayın | final |
| CancelConfirmText | Sure to cancel? | İptal etmek istediğinizden emin misiniz? | final |
| CancelTooltip | Click to cancel sorting | Sıralamayı kaldırmak için tıklayın | final |
| DeleteConfirmText | Sure to delete? | Silmek istediğinizden emin misiniz? | final |
| DescendTooltip | Click to sort descending | Azalan düzende sıralamak için tıklayın | final |
| Operating | Operation in progress, please wait. | İşlem sürüyor, lütfen bekleyin. | final |
| SelectAllFilterItems | Select all items | Tüm öğeleri seç | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.TrTR

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | İptal | final |
| Confirm | Confirm | Onayla | final |
| EmptyColorText | Transparent | Saydam | final |
