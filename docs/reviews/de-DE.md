# German (de-DE) translation review

Language tag: `de-DE` · Package suffix: `DeDE` · Text direction: left-to-right

## Review status

- 2026-12-21: AI-generated first translation of all units, state `translated`. Not reviewed by a native speaker.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- Promote a unit to `final` only after human review. The release workflow requires every unit to be `final`.

## Glossary and decisions

| English | de-DE | Note |
|---|---|---|
| Cancel / Abort | Abbrechen / Abbrechen | Both map to Abbrechen; Dialog Abort may deserve a distinct wording. |
| Upload | Hochladen / Upload | Verb `hochladen`, noun `Upload`. |
| item / items | Eintrag / Einträge |  |
| AM / PM | AM / PM | Kept: German UI normally uses 24-hour time; the 12-hour picker keeps the Latin markers. |
| Form messages | {0} ist erforderlich. | Formal `Sie` address throughout. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (translated 114).

## Checklist

### AtomUI.Controls.I18n.DeDE

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Abbrechen | translated |
| Clear | Clear | Leeren | translated |
| Close | Close | Schließen | translated |
| Delete | Delete | Löschen | translated |
| Edit | Edit | Bearbeiten | translated |
| HidePassword | Hide password | Passwort ausblenden | translated |
| Loading | Loading | Wird geladen | translated |
| NoData | No data | Keine Daten | translated |
| Ok | Ok | OK | translated |
| Optional | (optional) | (optional) | translated |
| OtpInvalid | Invalid code | Ungültiger Code | translated |
| OtpPosition | Position {0} of {1} | Position {0} von {1} | translated |
| Required | (required) | (erforderlich) | translated |
| Reset | Reset | Zurücksetzen | translated |
| Save | Save | Speichern | translated |
| ShowPassword | Show password | Passwort anzeigen | translated |
| Submit | Submit | Absenden | translated |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0} ist erforderlich. | translated |
| InvalidEmail | Enter a valid email address for {0}. | Geben Sie für {0} eine gültige E-Mail-Adresse ein. | translated |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} muss zwischen {1} und {2} Zeichen lang sein. | translated |
| InvalidRange | {0} must be between {1} and {2}. | {0} muss zwischen {1} und {2} liegen. | translated |
| InvalidUrl | Enter a valid URL for {0}. | Geben Sie für {0} eine gültige URL ein. | translated |
| InvalidValue | Enter a valid value for {0}. | Geben Sie für {0} einen gültigen Wert ein. | translated |

### AtomUI.Desktop.Controls.I18n.DeDE

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Verringern | translated |
| Increase | Increase | Erhöhen | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Monat | translated |
| Week | Week | Woche | translated |
| Year | Year | Jahr | translated |
| YearSuffix | `(empty string)` | `(empty string)` | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Geben Sie ein Datum ein, das dem Format und den Grenzen entspricht. | translated |
| Now | Now | Jetzt | translated |
| Today | Today | Heute | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Monat oder Jahr auswählen | translated |
| NextPage | Next page | Nächste Seite | translated |
| NextPeriod | Next period | Nächster Zeitraum | translated |
| PreviousPage | Previous page | Vorherige Seite | translated |
| PreviousPeriod | Previous period | Vorheriger Zeitraum | translated |
| Today | Today | Heute | translated |
| Week | Week | Woche | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Abbrechen | translated |
| Apply | Apply | Übernehmen | translated |
| Cancel | Cancel | Abbrechen | translated |
| Close | Close | Schließen | translated |
| Discard | Discard | Verwerfen | translated |
| Help | Help | Hilfe | translated |
| Ignore | Ignore | Ignorieren | translated |
| No | No | Nein | translated |
| NoToAll | No to All | Nein, alle | translated |
| Ok | OK | OK | translated |
| Open | Open | Öffnen | translated |
| Reload | Reload | Neu laden | translated |
| Reset | Reset | Zurücksetzen | translated |
| RestoreDefaults | Restore Defaults | Standardwerte wiederherstellen | translated |
| Retry | Retry | Wiederholen | translated |
| Save | Save | Speichern | translated |
| SaveAll | Save All | Alle speichern | translated |
| Yes | Yes | Ja | translated |
| YesToAll | Yes to All | Ja, alle | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Bild konnte nicht geladen werden | translated |
| Preview | Preview | Vorschau | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Suchen | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Gehe zu | translated |
| NextPageText | Next Page | Nächste Seite | translated |
| NextPagesTextFormat | Next {0} Pages | {0} Seiten vor | translated |
| PageText | Page | Seite | translated |
| PreviousPageText | Previous Page | Vorherige Seite | translated |
| PreviousPagesTextFormat | Previous {0} Pages | {0} Seiten zurück | translated |
| TotalInfoFormat | Total ${Total} items | Insgesamt ${Total} Einträge | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | QR-Code abgelaufen | translated |
| Refresh | Refresh | Aktualisieren | translated |
| Scanned | Scanned | Gescannt | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Tab schließen | translated |
| CloseAbove | Close Tabs Above | Tabs oberhalb schließen | translated |
| CloseAll | Close All Tabs | Alle Tabs schließen | translated |
| CloseBelow | Close Tabs Below | Tabs unterhalb schließen | translated |
| CloseLeft | Close Tabs to the Left | Tabs links schließen | translated |
| CloseOthers | Close Other Tabs | Andere Tabs schließen | translated |
| CloseRight | Close Tabs to the Right | Tabs rechts schließen | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | AM | translated |
| InvalidTime | Enter a time that matches the format, step and limits. | Geben Sie eine Uhrzeit ein, die dem Format, der Schrittweite und den Grenzen entspricht. | translated |
| Now | Now | Jetzt | translated |
| PMText | PM | PM | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Fertig | translated |
| Next | Next | Weiter | translated |
| Previous | Previous | Zurück | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Auswahl aufheben | translated |
| InvertSelectCurrentPage | invert current page | Auswahl auf dieser Seite umkehren | translated |
| Item | item | Eintrag | translated |
| Items | items | Einträge | translated |
| RemoveAll | remove all data | Alle entfernen | translated |
| RemoveCurrentPage | remove current page | Aktuelle Seite entfernen | translated |
| SelectAll | select all data | Alle auswählen | translated |
| SelectCurrentPage | select current page | Aktuelle Seite auswählen | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Datei herunterladen | translated |
| DragUploadHead | Click or drag file to this area to upload | Klicken oder Datei in diesen Bereich ziehen, um sie hochzuladen | translated |
| Preview | Preview file | Dateivorschau | translated |
| Queued | Queued... | In Warteschlange... | translated |
| Ready | Waiting to upload | Wartet auf Upload | translated |
| Rejected | Not accepted | Nicht akzeptiert | translated |
| Remove | Remove file | Datei entfernen | translated |
| Retry | Retry upload | Upload wiederholen | translated |
| SourceReleased | Select the file again to upload it. | Wählen Sie die Datei erneut aus, um sie hochzuladen. | translated |
| UploadFailed | Upload failed | Upload fehlgeschlagen | translated |
| Uploading | Uploading... | Wird hochgeladen... | translated |

### AtomUI.Desktop.Controls.DataGrid.I18n.DeDE

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Klicken, um aufsteigend zu sortieren | translated |
| CancelConfirmText | Sure to cancel? | Wirklich abbrechen? | translated |
| CancelTooltip | Click to cancel sorting | Klicken, um die Sortierung aufzuheben | translated |
| DeleteConfirmText | Sure to delete? | Wirklich löschen? | translated |
| DescendTooltip | Click to sort descending | Klicken, um absteigend zu sortieren | translated |
| Operating | Operation in progress, please wait. | Vorgang läuft, bitte warten. | translated |
| SelectAllFilterItems | Select all items | Alle Einträge auswählen | translated |

### AtomUI.Desktop.Controls.ColorPicker.I18n.DeDE

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Abbrechen | translated |
| Confirm | Confirm | Bestätigen | translated |
| EmptyColorText | Transparent | Transparent | translated |
