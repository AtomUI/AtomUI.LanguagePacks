# German (de-DE) translation review

Language tag: `de-DE` · Package suffix: `DeDE` · Text direction: left-to-right

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | de-DE | Note |
|---|---|---|
| Cancel / Abort | Abbrechen / Vorgang abbrechen | Abort stops the operation in progress. |
| Upload | Hochladen / Upload | Verb `hochladen`, noun `Upload`. |
| item / items | Eintrag / Einträge |  |
| AM / PM | AM / PM | Kept: German UI normally uses 24-hour time; the 12-hour picker keeps the Latin markers. |
| Form messages | {0} ist erforderlich. | Formal `Sie` address throughout. |
| Remove current page | Einträge dieser Seite entfernen | Transfer removes items on the current page from the target list. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.DeDE

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Abbrechen | final |
| Clear | Clear | Leeren | final |
| Close | Close | Schließen | final |
| Delete | Delete | Löschen | final |
| Edit | Edit | Bearbeiten | final |
| HidePassword | Hide password | Passwort ausblenden | final |
| Loading | Loading | Wird geladen | final |
| NoData | No data | Keine Daten | final |
| Ok | Ok | OK | final |
| Optional | (optional) | (optional) | final |
| OtpInvalid | Invalid code | Ungültiger Code | final |
| OtpPosition | Position {0} of {1} | Position {0} von {1} | final |
| Required | (required) | (erforderlich) | final |
| Reset | Reset | Zurücksetzen | final |
| Save | Save | Speichern | final |
| ShowPassword | Show password | Passwort anzeigen | final |
| Submit | Submit | Absenden | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0} ist erforderlich. | final |
| InvalidEmail | Enter a valid email address for {0}. | Geben Sie für {0} eine gültige E-Mail-Adresse ein. | final |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} muss zwischen {1} und {2} Zeichen lang sein. | final |
| InvalidRange | {0} must be between {1} and {2}. | {0} muss zwischen {1} und {2} liegen. | final |
| InvalidUrl | Enter a valid URL for {0}. | Geben Sie für {0} eine gültige URL ein. | final |
| InvalidValue | Enter a valid value for {0}. | Geben Sie für {0} einen gültigen Wert ein. | final |

### AtomUI.Desktop.Controls.I18n.DeDE

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Verringern | final |
| Increase | Increase | Erhöhen | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Monat | final |
| Week | Week | Woche | final |
| Year | Year | Jahr | final |
| YearSuffix | `(empty string)` | `(empty string)` | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Geben Sie ein Datum im vorgegebenen Format und im zulässigen Bereich ein. | final |
| Now | Now | Jetzt | final |
| Today | Today | Heute | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Monat oder Jahr auswählen | final |
| NextPage | Next page | Nächste Seite | final |
| NextPeriod | Next period | Nächster Zeitraum | final |
| PreviousPage | Previous page | Vorherige Seite | final |
| PreviousPeriod | Previous period | Vorheriger Zeitraum | final |
| Today | Today | Heute | final |
| Week | Week | Woche | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Vorgang abbrechen | final |
| Apply | Apply | Übernehmen | final |
| Cancel | Cancel | Abbrechen | final |
| Close | Close | Schließen | final |
| Discard | Discard | Verwerfen | final |
| Help | Help | Hilfe | final |
| Ignore | Ignore | Ignorieren | final |
| No | No | Nein | final |
| NoToAll | No to All | Nein für alle | final |
| Ok | OK | OK | final |
| Open | Open | Öffnen | final |
| Reload | Reload | Neu laden | final |
| Reset | Reset | Zurücksetzen | final |
| RestoreDefaults | Restore Defaults | Standardwerte wiederherstellen | final |
| Retry | Retry | Wiederholen | final |
| Save | Save | Speichern | final |
| SaveAll | Save All | Alle speichern | final |
| Yes | Yes | Ja | final |
| YesToAll | Yes to All | Ja für alle | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Bild konnte nicht geladen werden | final |
| Preview | Preview | Vorschau | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Suchen | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Gehe zu | final |
| NextPageText | Next Page | Nächste Seite | final |
| NextPagesTextFormat | Next {0} Pages | {0} Seiten vor | final |
| PageText | Page | Seite | final |
| PreviousPageText | Previous Page | Vorherige Seite | final |
| PreviousPagesTextFormat | Previous {0} Pages | {0} Seiten zurück | final |
| TotalInfoFormat | Total ${Total} items | Einträge insgesamt: ${Total} | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | QR-Code abgelaufen | final |
| Refresh | Refresh | Aktualisieren | final |
| Scanned | Scanned | Gescannt | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Tab schließen | final |
| CloseAbove | Close Tabs Above | Tabs oberhalb schließen | final |
| CloseAll | Close All Tabs | Alle Tabs schließen | final |
| CloseBelow | Close Tabs Below | Tabs unterhalb schließen | final |
| CloseLeft | Close Tabs to the Left | Tabs links schließen | final |
| CloseOthers | Close Other Tabs | Andere Tabs schließen | final |
| CloseRight | Close Tabs to the Right | Tabs rechts schließen | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | AM | final |
| InvalidTime | Enter a time that matches the format, step and limits. | Geben Sie eine Uhrzeit im vorgegebenen Format ein. Beachten Sie die Schrittweite und den gültigen Zeitbereich. | final |
| Now | Now | Jetzt | final |
| PMText | PM | PM | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Fertig | final |
| Next | Next | Weiter | final |
| Previous | Previous | Zurück | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Auswahl aufheben | final |
| InvertSelectCurrentPage | invert current page | Auswahl auf dieser Seite umkehren | final |
| Item | item | Eintrag | final |
| Items | items | Einträge | final |
| RemoveAll | remove all data | Alle entfernen | final |
| RemoveCurrentPage | remove current page | Einträge dieser Seite entfernen | final |
| SelectAll | select all data | Alle auswählen | final |
| SelectCurrentPage | select current page | Alle Einträge dieser Seite auswählen | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Datei herunterladen | final |
| DragUploadHead | Click or drag file to this area to upload | Klicken Sie hier oder ziehen Sie eine Datei in diesen Bereich, um sie hochzuladen. | final |
| Preview | Preview file | Dateivorschau | final |
| Queued | Queued... | In der Warteschlange … | final |
| Ready | Waiting to upload | Wartet auf Upload | final |
| Rejected | Not accepted | Nicht akzeptiert | final |
| Remove | Remove file | Datei entfernen | final |
| Retry | Retry upload | Upload wiederholen | final |
| SourceReleased | Select the file again to upload it. | Wählen Sie die Datei erneut aus, um sie hochzuladen. | final |
| UploadFailed | Upload failed | Upload fehlgeschlagen | final |
| Uploading | Uploading... | Wird hochgeladen … | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.DeDE

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Klicken Sie hier, um aufsteigend zu sortieren | final |
| CancelConfirmText | Sure to cancel? | Wirklich abbrechen? | final |
| CancelTooltip | Click to cancel sorting | Klicken Sie hier, um die Sortierung aufzuheben | final |
| DeleteConfirmText | Sure to delete? | Wirklich löschen? | final |
| DescendTooltip | Click to sort descending | Klicken Sie hier, um absteigend zu sortieren | final |
| Operating | Operation in progress, please wait. | Vorgang läuft, bitte warten. | final |
| SelectAllFilterItems | Select all items | Alle Einträge auswählen | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.DeDE

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Abbrechen | final |
| Confirm | Confirm | Bestätigen | final |
| EmptyColorText | Transparent | Transparent | final |
