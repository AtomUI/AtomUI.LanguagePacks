# Russian (ru-RU) translation review

Language tag: `ru-RU` · Package suffix: `RuRU` · Text direction: left-to-right

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | ru-RU | Note |
|---|---|---|
| Form messages | Поле «{0}» … | Wrapping the label in `Поле «…»` avoids case and gender agreement. |
| Next {0} Pages | Вперёд на {0} стр. | The abbreviation `стр.` avoids the three plural forms of `страница`. |
| Total ${Total} items | Всего: ${Total} | Count without a noun avoids plural forms; reviewers may prefer `элем.`. |
| item / items (Transfer) | элем. / элем. | Abbreviation, same reason. |
| Remove current page | Убрать элементы с этой страницы | Transfer removes items on the current page from the target list. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.RuRU

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Отмена | final |
| Clear | Clear | Очистить | final |
| Close | Close | Закрыть | final |
| Delete | Delete | Удалить | final |
| Edit | Edit | Изменить | final |
| HidePassword | Hide password | Скрыть пароль | final |
| Loading | Loading | Загрузка | final |
| NoData | No data | Нет данных | final |
| Ok | Ok | ОК | final |
| Optional | (optional) | (необязательно) | final |
| OtpInvalid | Invalid code | Неверный код | final |
| OtpPosition | Position {0} of {1} | Позиция {0} из {1} | final |
| Required | (required) | (обязательно) | final |
| Reset | Reset | Сбросить | final |
| Save | Save | Сохранить | final |
| ShowPassword | Show password | Показать пароль | final |
| Submit | Submit | Отправить | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | Поле «{0}» обязательно для заполнения. | final |
| InvalidEmail | Enter a valid email address for {0}. | Введите корректный адрес электронной почты в поле «{0}». | final |
| InvalidLength | {0} must be between {1} and {2} characters. | Длина поля «{0}» должна быть от {1} до {2} символов. | final |
| InvalidRange | {0} must be between {1} and {2}. | Значение поля «{0}» должно быть от {1} до {2}. | final |
| InvalidUrl | Enter a valid URL for {0}. | Введите корректный URL в поле «{0}». | final |
| InvalidValue | Enter a valid value for {0}. | Введите корректное значение в поле «{0}». | final |

### AtomUI.Desktop.Controls.I18n.RuRU

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Уменьшить | final |
| Increase | Increase | Увеличить | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Месяц | final |
| Week | Week | Неделя | final |
| Year | Year | Год | final |
| YearSuffix | `(empty string)` | `(empty string)` | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Введите дату в указанном формате и в допустимом диапазоне. | final |
| Now | Now | Сейчас | final |
| Today | Today | Сегодня | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Выберите месяц или год | final |
| NextPage | Next page | Следующая страница | final |
| NextPeriod | Next period | Следующий период | final |
| PreviousPage | Previous page | Предыдущая страница | final |
| PreviousPeriod | Previous period | Предыдущий период | final |
| Today | Today | Сегодня | final |
| Week | Week | Неделя | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Прервать | final |
| Apply | Apply | Применить | final |
| Cancel | Cancel | Отмена | final |
| Close | Close | Закрыть | final |
| Discard | Discard | Не сохранять | final |
| Help | Help | Справка | final |
| Ignore | Ignore | Пропустить | final |
| No | No | Нет | final |
| NoToAll | No to All | Нет для всех | final |
| Ok | OK | ОК | final |
| Open | Open | Открыть | final |
| Reload | Reload | Перезагрузить | final |
| Reset | Reset | Сбросить | final |
| RestoreDefaults | Restore Defaults | Восстановить значения по умолчанию | final |
| Retry | Retry | Повторить | final |
| Save | Save | Сохранить | final |
| SaveAll | Save All | Сохранить всё | final |
| Yes | Yes | Да | final |
| YesToAll | Yes to All | Да для всех | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Не удалось загрузить изображение | final |
| Preview | Preview | Просмотр | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Поиск | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Перейти | final |
| NextPageText | Next Page | Следующая страница | final |
| NextPagesTextFormat | Next {0} Pages | Вперёд на {0} стр. | final |
| PageText | Page | стр. | final |
| PreviousPageText | Previous Page | Предыдущая страница | final |
| PreviousPagesTextFormat | Previous {0} Pages | Назад на {0} стр. | final |
| TotalInfoFormat | Total ${Total} items | Всего: ${Total} | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | Срок действия QR-кода истёк | final |
| Refresh | Refresh | Обновить | final |
| Scanned | Scanned | Отсканировано | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Закрыть вкладку | final |
| CloseAbove | Close Tabs Above | Закрыть вкладки выше | final |
| CloseAll | Close All Tabs | Закрыть все вкладки | final |
| CloseBelow | Close Tabs Below | Закрыть вкладки ниже | final |
| CloseLeft | Close Tabs to the Left | Закрыть вкладки слева | final |
| CloseOthers | Close Other Tabs | Закрыть другие вкладки | final |
| CloseRight | Close Tabs to the Right | Закрыть вкладки справа | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | AM | final |
| InvalidTime | Enter a time that matches the format, step and limits. | Введите время в указанном формате с учётом шага и допустимого диапазона. | final |
| Now | Now | Сейчас | final |
| PMText | PM | PM | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Завершить | final |
| Next | Next | Далее | final |
| Previous | Previous | Назад | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Снять выделение | final |
| InvertSelectCurrentPage | invert current page | Инвертировать выделение на этой странице | final |
| Item | item | элем. | final |
| Items | items | элем. | final |
| RemoveAll | remove all data | Убрать все элементы | final |
| RemoveCurrentPage | remove current page | Убрать элементы с этой страницы | final |
| SelectAll | select all data | Выбрать всё | final |
| SelectCurrentPage | select current page | Выбрать всё на этой странице | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Скачать файл | final |
| DragUploadHead | Click or drag file to this area to upload | Нажмите здесь или перетащите файл в эту область, чтобы загрузить его. | final |
| Preview | Preview file | Просмотреть файл | final |
| Queued | Queued... | В очереди… | final |
| Ready | Waiting to upload | Ожидает загрузки | final |
| Rejected | Not accepted | Файл отклонён | final |
| Remove | Remove file | Убрать файл из списка | final |
| Retry | Retry upload | Повторить загрузку | final |
| SourceReleased | Select the file again to upload it. | Выберите файл повторно, чтобы загрузить его. | final |
| UploadFailed | Upload failed | Ошибка загрузки | final |
| Uploading | Uploading... | Загрузка… | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.RuRU

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Нажмите для сортировки по возрастанию | final |
| CancelConfirmText | Sure to cancel? | Действительно отменить? | final |
| CancelTooltip | Click to cancel sorting | Нажмите, чтобы отменить сортировку | final |
| DeleteConfirmText | Sure to delete? | Действительно удалить? | final |
| DescendTooltip | Click to sort descending | Нажмите для сортировки по убыванию | final |
| Operating | Operation in progress, please wait. | Выполняется операция, подождите. | final |
| SelectAllFilterItems | Select all items | Выбрать все элементы | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.RuRU

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Отмена | final |
| Confirm | Confirm | Подтвердить | final |
| EmptyColorText | Transparent | Прозрачный | final |
