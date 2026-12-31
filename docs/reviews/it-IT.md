# Italian (it-IT) translation review

Language tag: `it-IT` · Package suffix: `ItIT` · Text direction: left-to-right

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | it-IT | Note |
|---|---|---|
| Address | tu | Informal imperative (`Inserisci`, `Fai clic`). |
| item / items | elemento / elementi |  |
| Form messages | Il campo «{0}» è obbligatorio. | The adjective agrees with campo, regardless of the field label. |
| Remove current page | Rimuovi gli elementi di questa pagina | Transfer removes items on the current page from the target list. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.ItIT

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Annulla | final |
| Clear | Clear | Cancella | final |
| Close | Close | Chiudi | final |
| Delete | Delete | Elimina | final |
| Edit | Edit | Modifica | final |
| HidePassword | Hide password | Nascondi password | final |
| Loading | Loading | Caricamento | final |
| NoData | No data | Nessun dato | final |
| Ok | Ok | OK | final |
| Optional | (optional) | (facoltativo) | final |
| OtpInvalid | Invalid code | Codice non valido | final |
| OtpPosition | Position {0} of {1} | Posizione {0} di {1} | final |
| Required | (required) | (obbligatorio) | final |
| Reset | Reset | Reimposta | final |
| Save | Save | Salva | final |
| ShowPassword | Show password | Mostra password | final |
| Submit | Submit | Invia | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | Il campo «{0}» è obbligatorio. | final |
| InvalidEmail | Enter a valid email address for {0}. | Inserisci un indirizzo email valido per {0}. | final |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} deve contenere tra {1} e {2} caratteri. | final |
| InvalidRange | {0} must be between {1} and {2}. | Il valore del campo «{0}» deve essere compreso tra {1} e {2}. | final |
| InvalidUrl | Enter a valid URL for {0}. | Inserisci un URL valido per {0}. | final |
| InvalidValue | Enter a valid value for {0}. | Inserisci un valore valido per {0}. | final |

### AtomUI.Desktop.Controls.I18n.ItIT

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Diminuisci | final |
| Increase | Increase | Aumenta | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Mese | final |
| Week | Week | Settimana | final |
| Year | Year | Anno | final |
| YearSuffix | `(empty string)` | `(empty string)` | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Inserisci una data nel formato richiesto e nell’intervallo consentito. | final |
| Now | Now | Adesso | final |
| Today | Today | Oggi | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Scegli mese o anno | final |
| NextPage | Next page | Pagina successiva | final |
| NextPeriod | Next period | Periodo successivo | final |
| PreviousPage | Previous page | Pagina precedente | final |
| PreviousPeriod | Previous period | Periodo precedente | final |
| Today | Today | Oggi | final |
| Week | Week | Settimana | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Interrompi | final |
| Apply | Apply | Applica | final |
| Cancel | Cancel | Annulla | final |
| Close | Close | Chiudi | final |
| Discard | Discard | Scarta | final |
| Help | Help | Guida | final |
| Ignore | Ignore | Ignora | final |
| No | No | No | final |
| NoToAll | No to All | No a tutti | final |
| Ok | OK | OK | final |
| Open | Open | Apri | final |
| Reload | Reload | Ricarica | final |
| Reset | Reset | Reimposta | final |
| RestoreDefaults | Restore Defaults | Ripristina valori predefiniti | final |
| Retry | Retry | Riprova | final |
| Save | Save | Salva | final |
| SaveAll | Save All | Salva tutto | final |
| Yes | Yes | Sì | final |
| YesToAll | Yes to All | Sì a tutti | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Impossibile caricare l’immagine | final |
| Preview | Preview | Anteprima | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Cerca | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Vai a | final |
| NextPageText | Next Page | Pagina successiva | final |
| NextPagesTextFormat | Next {0} Pages | {0} pagine successive | final |
| PageText | Page | pagina | final |
| PreviousPageText | Previous Page | Pagina precedente | final |
| PreviousPagesTextFormat | Previous {0} Pages | {0} pagine precedenti | final |
| TotalInfoFormat | Total ${Total} items | Totale elementi: ${Total} | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | Codice QR scaduto | final |
| Refresh | Refresh | Aggiorna | final |
| Scanned | Scanned | Scansionato | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Chiudi scheda | final |
| CloseAbove | Close Tabs Above | Chiudi le schede sopra | final |
| CloseAll | Close All Tabs | Chiudi tutte le schede | final |
| CloseBelow | Close Tabs Below | Chiudi le schede sotto | final |
| CloseLeft | Close Tabs to the Left | Chiudi le schede a sinistra | final |
| CloseOthers | Close Other Tabs | Chiudi le altre schede | final |
| CloseRight | Close Tabs to the Right | Chiudi le schede a destra | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | AM | final |
| InvalidTime | Enter a time that matches the format, step and limits. | Inserisci un orario che rispetti il formato, il passo e i limiti indicati. | final |
| Now | Now | Adesso | final |
| PMText | PM | PM | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Fine | final |
| Next | Next | Avanti | final |
| Previous | Previous | Indietro | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Deseleziona tutto | final |
| InvertSelectCurrentPage | invert current page | Inverti la selezione in questa pagina | final |
| Item | item | elemento | final |
| Items | items | elementi | final |
| RemoveAll | remove all data | Rimuovi tutto | final |
| RemoveCurrentPage | remove current page | Rimuovi gli elementi di questa pagina | final |
| SelectAll | select all data | Seleziona tutto | final |
| SelectCurrentPage | select current page | Seleziona tutto in questa pagina | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Scarica file | final |
| DragUploadHead | Click or drag file to this area to upload | Fai clic qui o trascina un file in quest’area per caricarlo. | final |
| Preview | Preview file | Anteprima file | final |
| Queued | Queued... | In coda… | final |
| Ready | Waiting to upload | In attesa di caricamento | final |
| Rejected | Not accepted | Non accettato | final |
| Remove | Remove file | Rimuovi file | final |
| Retry | Retry upload | Riprova a caricare il file | final |
| SourceReleased | Select the file again to upload it. | Seleziona di nuovo il file per caricarlo. | final |
| UploadFailed | Upload failed | Caricamento non riuscito | final |
| Uploading | Uploading... | Caricamento in corso… | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.ItIT

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Fai clic per ordinare in modo crescente | final |
| CancelConfirmText | Sure to cancel? | Annullare davvero? | final |
| CancelTooltip | Click to cancel sorting | Fai clic per annullare l’ordinamento | final |
| DeleteConfirmText | Sure to delete? | Eliminare davvero? | final |
| DescendTooltip | Click to sort descending | Fai clic per ordinare in modo decrescente | final |
| Operating | Operation in progress, please wait. | Operazione in corso. Attendi. | final |
| SelectAllFilterItems | Select all items | Seleziona tutti gli elementi | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.ItIT

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Annulla | final |
| Confirm | Confirm | Conferma | final |
| EmptyColorText | Transparent | Trasparente | final |
