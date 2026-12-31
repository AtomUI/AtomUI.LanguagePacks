# Arabic (Saudi Arabia) (ar-SA) translation review

Language tag: `ar-SA` · Package suffix: `ArSA` · Text direction: right-to-left

## Review status

- 2026-12-21: AI-generated first translation of all units, state `translated`. Not reviewed by a native speaker.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- Promote a unit to `final` only after human review. The release workflow requires every unit to be `final`.

## Glossary and decisions

| English | ar-SA | Note |
|---|---|---|
| Direction | RTL | Verified at run time: LanguageState.TextDirection and FlowDirection are right-to-left. |
| AM / PM | ص / م | CLDR ar markers. |
| Next {0} Pages | التقدّم {0} صفحات | Arabic plural depends on the number (dual, 3–10, 11+); needs native review. |
| Total ${Total} items | الإجمالي: ${Total} | Count without a noun avoids number agreement. |
| Reference | — | Ant Design ships ar_EG, not ar_SA; terminology needs a Saudi reviewer. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (translated 114).

## Checklist

### AtomUI.Controls.I18n.ArSA

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | إلغاء | translated |
| Clear | Clear | مسح | translated |
| Close | Close | إغلاق | translated |
| Delete | Delete | حذف | translated |
| Edit | Edit | تعديل | translated |
| HidePassword | Hide password | إخفاء كلمة المرور | translated |
| Loading | Loading | جارٍ التحميل | translated |
| NoData | No data | لا توجد بيانات | translated |
| Ok | Ok | موافق | translated |
| Optional | (optional) | (اختياري) | translated |
| OtpInvalid | Invalid code | الرمز غير صالح | translated |
| OtpPosition | Position {0} of {1} | الموضع {0} من {1} | translated |
| Required | (required) | (مطلوب) | translated |
| Reset | Reset | إعادة تعيين | translated |
| Save | Save | حفظ | translated |
| ShowPassword | Show password | إظهار كلمة المرور | translated |
| Submit | Submit | إرسال | translated |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | الحقل {0} مطلوب. | translated |
| InvalidEmail | Enter a valid email address for {0}. | أدخل عنوان بريد إلكتروني صالحًا في الحقل {0}. | translated |
| InvalidLength | {0} must be between {1} and {2} characters. | يجب أن يتراوح طول الحقل {0} بين {1} و{2} حرفًا. | translated |
| InvalidRange | {0} must be between {1} and {2}. | يجب أن تتراوح قيمة الحقل {0} بين {1} و{2}. | translated |
| InvalidUrl | Enter a valid URL for {0}. | أدخل عنوان URL صالحًا في الحقل {0}. | translated |
| InvalidValue | Enter a valid value for {0}. | أدخل قيمة صالحة في الحقل {0}. | translated |

### AtomUI.Desktop.Controls.I18n.ArSA

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | إنقاص | translated |
| Increase | Increase | زيادة | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | شهر | translated |
| Week | Week | أسبوع | translated |
| Year | Year | سنة | translated |
| YearSuffix | `(empty string)` | `(empty string)` | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | أدخل تاريخًا يطابق التنسيق والحدود المسموح بها. | translated |
| Now | Now | الآن | translated |
| Today | Today | اليوم | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | اختر الشهر أو السنة | translated |
| NextPage | Next page | الصفحة التالية | translated |
| NextPeriod | Next period | الفترة التالية | translated |
| PreviousPage | Previous page | الصفحة السابقة | translated |
| PreviousPeriod | Previous period | الفترة السابقة | translated |
| Today | Today | اليوم | translated |
| Week | Week | أسبوع | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | إيقاف | translated |
| Apply | Apply | تطبيق | translated |
| Cancel | Cancel | إلغاء | translated |
| Close | Close | إغلاق | translated |
| Discard | Discard | تجاهل التغييرات | translated |
| Help | Help | تعليمات | translated |
| Ignore | Ignore | تجاهل | translated |
| No | No | لا | translated |
| NoToAll | No to All | لا للكل | translated |
| Ok | OK | موافق | translated |
| Open | Open | فتح | translated |
| Reload | Reload | إعادة التحميل | translated |
| Reset | Reset | إعادة تعيين | translated |
| RestoreDefaults | Restore Defaults | استعادة الإعدادات الافتراضية | translated |
| Retry | Retry | إعادة المحاولة | translated |
| Save | Save | حفظ | translated |
| SaveAll | Save All | حفظ الكل | translated |
| Yes | Yes | نعم | translated |
| YesToAll | Yes to All | نعم للكل | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | تعذّر تحميل الصورة | translated |
| Preview | Preview | معاينة | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | بحث | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | الانتقال إلى | translated |
| NextPageText | Next Page | الصفحة التالية | translated |
| NextPagesTextFormat | Next {0} Pages | التقدّم {0} صفحات | translated |
| PageText | Page | الصفحة | translated |
| PreviousPageText | Previous Page | الصفحة السابقة | translated |
| PreviousPagesTextFormat | Previous {0} Pages | الرجوع {0} صفحات | translated |
| TotalInfoFormat | Total ${Total} items | الإجمالي: ${Total} | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | انتهت صلاحية رمز QR | translated |
| Refresh | Refresh | تحديث | translated |
| Scanned | Scanned | تم المسح | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | إغلاق علامة التبويب | translated |
| CloseAbove | Close Tabs Above | إغلاق علامات التبويب أعلاه | translated |
| CloseAll | Close All Tabs | إغلاق جميع علامات التبويب | translated |
| CloseBelow | Close Tabs Below | إغلاق علامات التبويب أدناه | translated |
| CloseLeft | Close Tabs to the Left | إغلاق علامات التبويب على اليسار | translated |
| CloseOthers | Close Other Tabs | إغلاق علامات التبويب الأخرى | translated |
| CloseRight | Close Tabs to the Right | إغلاق علامات التبويب على اليمين | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | ص | translated |
| InvalidTime | Enter a time that matches the format, step and limits. | أدخل وقتًا يطابق التنسيق والخطوة والحدود المسموح بها. | translated |
| Now | Now | الآن | translated |
| PMText | PM | م | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | إنهاء | translated |
| Next | Next | التالي | translated |
| Previous | Previous | السابق | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | إلغاء تحديد الكل | translated |
| InvertSelectCurrentPage | invert current page | عكس تحديد الصفحة الحالية | translated |
| Item | item | عنصر | translated |
| Items | items | عناصر | translated |
| RemoveAll | remove all data | إزالة الكل | translated |
| RemoveCurrentPage | remove current page | إزالة الصفحة الحالية | translated |
| SelectAll | select all data | تحديد الكل | translated |
| SelectCurrentPage | select current page | تحديد الصفحة الحالية | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | تنزيل الملف | translated |
| DragUploadHead | Click or drag file to this area to upload | انقر أو اسحب ملفًا إلى هذه المنطقة لتحميله | translated |
| Preview | Preview file | معاينة الملف | translated |
| Queued | Queued... | في قائمة الانتظار... | translated |
| Ready | Waiting to upload | بانتظار التحميل | translated |
| Rejected | Not accepted | غير مقبول | translated |
| Remove | Remove file | إزالة الملف | translated |
| Retry | Retry upload | إعادة محاولة التحميل | translated |
| SourceReleased | Select the file again to upload it. | اختر الملف مرة أخرى لتحميله. | translated |
| UploadFailed | Upload failed | فشل التحميل | translated |
| Uploading | Uploading... | جارٍ التحميل... | translated |

### AtomUI.Desktop.Controls.DataGrid.I18n.ArSA

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | انقر للترتيب تصاعديًا | translated |
| CancelConfirmText | Sure to cancel? | هل تريد الإلغاء بالتأكيد؟ | translated |
| CancelTooltip | Click to cancel sorting | انقر لإلغاء الترتيب | translated |
| DeleteConfirmText | Sure to delete? | هل تريد الحذف بالتأكيد؟ | translated |
| DescendTooltip | Click to sort descending | انقر للترتيب تنازليًا | translated |
| Operating | Operation in progress, please wait. | العملية قيد التنفيذ، يرجى الانتظار. | translated |
| SelectAllFilterItems | Select all items | تحديد كل العناصر | translated |

### AtomUI.Desktop.Controls.ColorPicker.I18n.ArSA

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | إلغاء | translated |
| Confirm | Confirm | تأكيد | translated |
| EmptyColorText | Transparent | شفاف | translated |
