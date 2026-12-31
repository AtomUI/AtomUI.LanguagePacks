# Russian (ru-RU) translation review

Language tag: `ru-RU` · Package suffix: `RuRU` · Text direction: left-to-right

## Review status

- 2026-12-21: AI-generated first translation of all units, state `translated`. Not reviewed by a native speaker.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- Promote a unit to `final` only after human review. The release workflow requires every unit to be `final`.

## Glossary and decisions

| English | ru-RU | Note |
|---|---|---|
| Form messages | Поле «{0}» … | Wrapping the label in `Поле «…»` avoids case and gender agreement. |
| Next {0} Pages | Вперёд на {0} стр. | The abbreviation `стр.` avoids the three plural forms of `страница`. |
| Total ${Total} items | Всего: ${Total} | Count without a noun avoids plural forms; reviewers may prefer `элем.`. |
| item / items (Transfer) | элем. / элем. | Abbreviation, same reason. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (translated 114).

## Checklist

### AtomUI.Controls.I18n.RuRU

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Отмена | translated |
| Clear | Clear | Очистить | translated |
| Close | Close | Закрыть | translated |
| Delete | Delete | Удалить | translated |
| Edit | Edit | Изменить | translated |
| HidePassword | Hide password | Скрыть пароль | translated |
| Loading | Loading | Загрузка | translated |
| NoData | No data | Нет данных | translated |
| Ok | Ok | ОК | translated |
| Optional | (optional) | (необязательно) | translated |
| OtpInvalid | Invalid code | Неверный код | translated |
| OtpPosition | Position {0} of {1} | Позиция {0} из {1} | translated |
| Required | (required) | (обязательно) | translated |
| Reset | Reset | Сбросить | translated |
| Save | Save | Сохранить | translated |
| ShowPassword | Show password | Показать пароль | translated |
| Submit | Submit | Отправить | translated |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | Поле «{0}» обязательно для заполнения. | translated |
| InvalidEmail | Enter a valid email address for {0}. | Введите корректный адрес электронной почты в поле «{0}». | translated |
| InvalidLength | {0} must be between {1} and {2} characters. | Длина поля «{0}» должна быть от {1} до {2} символов. | translated |
| InvalidRange | {0} must be between {1} and {2}. | Значение поля «{0}» должно быть от {1} до {2}. | translated |
| InvalidUrl | Enter a valid URL for {0}. | Введите корректный URL в поле «{0}». | translated |
| InvalidValue | Enter a valid value for {0}. | Введите корректное значение в поле «{0}». | translated |

### AtomUI.Desktop.Controls.I18n.RuRU

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Уменьшить | translated |
| Increase | Increase | Увеличить | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Месяц | translated |
| Week | Week | Неделя | translated |
| Year | Year | Год | translated |
| YearSuffix | `(empty string)` | `(empty string)` | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Введите дату в допустимом формате и диапазоне. | translated |
| Now | Now | Сейчас | translated |
| Today | Today | Сегодня | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Выберите месяц или год | translated |
| NextPage | Next page | Следующая страница | translated |
| NextPeriod | Next period | Следующий период | translated |
| PreviousPage | Previous page | Предыдущая страница | translated |
| PreviousPeriod | Previous period | Предыдущий период | translated |
| Today | Today | Сегодня | translated |
| Week | Week | Неделя | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Прервать | translated |
| Apply | Apply | Применить | translated |
| Cancel | Cancel | Отмена | translated |
| Close | Close | Закрыть | translated |
| Discard | Discard | Не сохранять | translated |
| Help | Help | Справка | translated |
| Ignore | Ignore | Пропустить | translated |
| No | No | Нет | translated |
| NoToAll | No to All | Нет для всех | translated |
| Ok | OK | ОК | translated |
| Open | Open | Открыть | translated |
| Reload | Reload | Перезагрузить | translated |
| Reset | Reset | Сбросить | translated |
| RestoreDefaults | Restore Defaults | Восстановить значения по умолчанию | translated |
| Retry | Retry | Повторить | translated |
| Save | Save | Сохранить | translated |
| SaveAll | Save All | Сохранить все | translated |
| Yes | Yes | Да | translated |
| YesToAll | Yes to All | Да для всех | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Не удалось загрузить изображение | translated |
| Preview | Preview | Просмотр | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Поиск | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Перейти | translated |
| NextPageText | Next Page | Следующая страница | translated |
| NextPagesTextFormat | Next {0} Pages | Вперёд на {0} стр. | translated |
| PageText | Page | стр. | translated |
| PreviousPageText | Previous Page | Предыдущая страница | translated |
| PreviousPagesTextFormat | Previous {0} Pages | Назад на {0} стр. | translated |
| TotalInfoFormat | Total ${Total} items | Всего: ${Total} | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | Срок действия QR-кода истёк | translated |
| Refresh | Refresh | Обновить | translated |
| Scanned | Scanned | Отсканировано | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Закрыть вкладку | translated |
| CloseAbove | Close Tabs Above | Закрыть вкладки выше | translated |
| CloseAll | Close All Tabs | Закрыть все вкладки | translated |
| CloseBelow | Close Tabs Below | Закрыть вкладки ниже | translated |
| CloseLeft | Close Tabs to the Left | Закрыть вкладки слева | translated |
| CloseOthers | Close Other Tabs | Закрыть другие вкладки | translated |
| CloseRight | Close Tabs to the Right | Закрыть вкладки справа | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | AM | translated |
| InvalidTime | Enter a time that matches the format, step and limits. | Введите время в допустимом формате, с допустимым шагом и в допустимом диапазоне. | translated |
| Now | Now | Сейчас | translated |
| PMText | PM | PM | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Завершить | translated |
| Next | Next | Далее | translated |
| Previous | Previous | Назад | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Снять выделение со всех | translated |
| InvertSelectCurrentPage | invert current page | Инвертировать выбор на странице | translated |
| Item | item | элем. | translated |
| Items | items | элем. | translated |
| RemoveAll | remove all data | Удалить все | translated |
| RemoveCurrentPage | remove current page | Удалить текущую страницу | translated |
| SelectAll | select all data | Выбрать все | translated |
| SelectCurrentPage | select current page | Выбрать текущую страницу | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Скачать файл | translated |
| DragUploadHead | Click or drag file to this area to upload | Нажмите или перетащите файл в эту область для загрузки | translated |
| Preview | Preview file | Просмотреть файл | translated |
| Queued | Queued... | В очереди... | translated |
| Ready | Waiting to upload | Ожидает загрузки | translated |
| Rejected | Not accepted | Не принято | translated |
| Remove | Remove file | Удалить файл | translated |
| Retry | Retry upload | Повторить загрузку | translated |
| SourceReleased | Select the file again to upload it. | Выберите файл повторно, чтобы загрузить его. | translated |
| UploadFailed | Upload failed | Ошибка загрузки | translated |
| Uploading | Uploading... | Загрузка... | translated |

### AtomUI.Desktop.Controls.DataGrid.I18n.RuRU

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Нажмите для сортировки по возрастанию | translated |
| CancelConfirmText | Sure to cancel? | Действительно отменить? | translated |
| CancelTooltip | Click to cancel sorting | Нажмите, чтобы отменить сортировку | translated |
| DeleteConfirmText | Sure to delete? | Действительно удалить? | translated |
| DescendTooltip | Click to sort descending | Нажмите для сортировки по убыванию | translated |
| Operating | Operation in progress, please wait. | Выполняется операция, подождите. | translated |
| SelectAllFilterItems | Select all items | Выбрать все элементы | translated |

### AtomUI.Desktop.Controls.ColorPicker.I18n.RuRU

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Отмена | translated |
| Confirm | Confirm | Подтвердить | translated |
| EmptyColorText | Transparent | Прозрачный | translated |
