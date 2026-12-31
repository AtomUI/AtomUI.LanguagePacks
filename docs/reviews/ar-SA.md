# Arabic (Saudi Arabia) (ar-SA) translation review

Language tag: `ar-SA` · Package suffix: `ArSA` · Text direction: right-to-left

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | ar-SA | Note |
|---|---|---|
| Direction | RTL | Verified at run time: LanguageState.TextDirection and FlowDirection are right-to-left. |
| AM / PM | ص / م | CLDR ar markers. |
| Next {0} Pages | التقدّم {0} صفحات | The 6.4.2 pager jumps by three or five pages, both of which take the plural. |
| Total ${Total} items | الإجمالي: ${Total} | Count without a noun avoids number agreement. |
| Reference | — | Ant Design ships ar_EG, not ar_SA; terminology needs a Saudi reviewer. |
| Remove current page | إزالة عناصر هذه الصفحة | Transfer removes items on the current page from the target list. |
| Upload / Download | رفع / تنزيل | Keep the transfer direction explicit. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.ArSA

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | إلغاء | final |
| Clear | Clear | مسح | final |
| Close | Close | إغلاق | final |
| Delete | Delete | حذف | final |
| Edit | Edit | تعديل | final |
| HidePassword | Hide password | إخفاء كلمة المرور | final |
| Loading | Loading | جارٍ التحميل | final |
| NoData | No data | لا توجد بيانات | final |
| Ok | Ok | موافق | final |
| Optional | (optional) | (اختياري) | final |
| OtpInvalid | Invalid code | الرمز غير صالح | final |
| OtpPosition | Position {0} of {1} | الموضع {0} من {1} | final |
| Required | (required) | (مطلوب) | final |
| Reset | Reset | إعادة تعيين | final |
| Save | Save | حفظ | final |
| ShowPassword | Show password | إظهار كلمة المرور | final |
| Submit | Submit | إرسال | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | الحقل {0} مطلوب. | final |
| InvalidEmail | Enter a valid email address for {0}. | أدخل عنوان بريد إلكتروني صالحًا في الحقل {0}. | final |
| InvalidLength | {0} must be between {1} and {2} characters. | يجب أن يكون عدد الأحرف في الحقل «{0}» بين {1} و{2}. | final |
| InvalidRange | {0} must be between {1} and {2}. | يجب أن تتراوح قيمة الحقل {0} بين {1} و{2}. | final |
| InvalidUrl | Enter a valid URL for {0}. | أدخل عنوان URL صالحًا في الحقل {0}. | final |
| InvalidValue | Enter a valid value for {0}. | أدخل قيمة صالحة في الحقل {0}. | final |

### AtomUI.Desktop.Controls.I18n.ArSA

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | إنقاص | final |
| Increase | Increase | زيادة | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | شهر | final |
| Week | Week | أسبوع | final |
| Year | Year | سنة | final |
| YearSuffix | `(empty string)` | `(empty string)` | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | أدخل تاريخًا بالتنسيق المطلوب وضمن النطاق المسموح به. | final |
| Now | Now | الآن | final |
| Today | Today | اليوم | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | اختر الشهر أو السنة | final |
| NextPage | Next page | الصفحة التالية | final |
| NextPeriod | Next period | الفترة التالية | final |
| PreviousPage | Previous page | الصفحة السابقة | final |
| PreviousPeriod | Previous period | الفترة السابقة | final |
| Today | Today | اليوم | final |
| Week | Week | أسبوع | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | إيقاف | final |
| Apply | Apply | تطبيق | final |
| Cancel | Cancel | إلغاء | final |
| Close | Close | إغلاق | final |
| Discard | Discard | تجاهل التغييرات | final |
| Help | Help | مساعدة | final |
| Ignore | Ignore | تجاهل | final |
| No | No | لا | final |
| NoToAll | No to All | لا للكل | final |
| Ok | OK | موافق | final |
| Open | Open | فتح | final |
| Reload | Reload | إعادة التحميل | final |
| Reset | Reset | إعادة تعيين | final |
| RestoreDefaults | Restore Defaults | استعادة الإعدادات الافتراضية | final |
| Retry | Retry | إعادة المحاولة | final |
| Save | Save | حفظ | final |
| SaveAll | Save All | حفظ الكل | final |
| Yes | Yes | نعم | final |
| YesToAll | Yes to All | نعم للكل | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | تعذّر تحميل الصورة | final |
| Preview | Preview | معاينة | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | بحث | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | الانتقال إلى | final |
| NextPageText | Next Page | الصفحة التالية | final |
| NextPagesTextFormat | Next {0} Pages | التقدّم {0} صفحات | final |
| PageText | Page | الصفحة | final |
| PreviousPageText | Previous Page | الصفحة السابقة | final |
| PreviousPagesTextFormat | Previous {0} Pages | الرجوع {0} صفحات | final |
| TotalInfoFormat | Total ${Total} items | الإجمالي: ${Total} | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | انتهت صلاحية رمز QR | final |
| Refresh | Refresh | تحديث | final |
| Scanned | Scanned | تم مسح رمز QR ضوئيًا | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | إغلاق علامة التبويب | final |
| CloseAbove | Close Tabs Above | إغلاق علامات التبويب أعلاه | final |
| CloseAll | Close All Tabs | إغلاق جميع علامات التبويب | final |
| CloseBelow | Close Tabs Below | إغلاق علامات التبويب أدناه | final |
| CloseLeft | Close Tabs to the Left | إغلاق علامات التبويب على اليسار | final |
| CloseOthers | Close Other Tabs | إغلاق علامات التبويب الأخرى | final |
| CloseRight | Close Tabs to the Right | إغلاق علامات التبويب على اليمين | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | ص | final |
| InvalidTime | Enter a time that matches the format, step and limits. | أدخل وقتًا بالتنسيق المطلوب مع مراعاة الفاصل الزمني والنطاق المسموح به. | final |
| Now | Now | الآن | final |
| PMText | PM | م | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | إنهاء | final |
| Next | Next | التالي | final |
| Previous | Previous | السابق | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | إلغاء تحديد الكل | final |
| InvertSelectCurrentPage | invert current page | عكس التحديد في هذه الصفحة | final |
| Item | item | عنصر | final |
| Items | items | عناصر | final |
| RemoveAll | remove all data | إزالة الكل | final |
| RemoveCurrentPage | remove current page | إزالة عناصر هذه الصفحة | final |
| SelectAll | select all data | تحديد الكل | final |
| SelectCurrentPage | select current page | تحديد كل عناصر هذه الصفحة | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | تنزيل الملف | final |
| DragUploadHead | Click or drag file to this area to upload | انقر هنا أو اسحب ملفًا إلى هذه المنطقة لرفعه. | final |
| Preview | Preview file | معاينة الملف | final |
| Queued | Queued... | في قائمة الانتظار… | final |
| Ready | Waiting to upload | بانتظار الرفع | final |
| Rejected | Not accepted | غير مقبول | final |
| Remove | Remove file | إزالة الملف | final |
| Retry | Retry upload | إعادة محاولة الرفع | final |
| SourceReleased | Select the file again to upload it. | اختر الملف مرة أخرى لرفعه. | final |
| UploadFailed | Upload failed | فشل رفع الملف | final |
| Uploading | Uploading... | جارٍ رفع الملف… | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.ArSA

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | انقر للفرز تصاعديًا | final |
| CancelConfirmText | Sure to cancel? | هل تريد الإلغاء بالتأكيد؟ | final |
| CancelTooltip | Click to cancel sorting | انقر لإلغاء الفرز | final |
| DeleteConfirmText | Sure to delete? | هل تريد الحذف بالتأكيد؟ | final |
| DescendTooltip | Click to sort descending | انقر للفرز تنازليًا | final |
| Operating | Operation in progress, please wait. | العملية قيد التنفيذ، يرجى الانتظار. | final |
| SelectAllFilterItems | Select all items | تحديد كل العناصر | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.ArSA

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | إلغاء | final |
| Confirm | Confirm | تأكيد | final |
| EmptyColorText | Transparent | شفاف | final |
