# French (fr-FR) translation review

Language tag: `fr-FR` · Package suffix: `FrFR` · Text direction: left-to-right

## Review status

- 2026-12-21: AI-generated first translation of all units, state `translated`. Not reviewed by a native speaker.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- Promote a unit to `final` only after human review. The release workflow requires every unit to be `final`.

## Glossary and decisions

| English | fr-FR | Note |
|---|---|---|
| Question marks | … ? | Narrow no-break space before `?` is typed as a regular space; check typography. |
| Upload | Importer | Microsoft French style; Ant Design fr_FR uses `Téléverser`/`Envoyer` in places. |
| Discard | Ignorer les modifications | Distinguished from Ignore (`Ignorer`). |
| Form messages | {0} est obligatoire. | Adjective agreement with the field label's gender is not possible; masculine default. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (translated 114).

## Checklist

### AtomUI.Controls.I18n.FrFR

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Annuler | translated |
| Clear | Clear | Effacer | translated |
| Close | Close | Fermer | translated |
| Delete | Delete | Supprimer | translated |
| Edit | Edit | Modifier | translated |
| HidePassword | Hide password | Masquer le mot de passe | translated |
| Loading | Loading | Chargement | translated |
| NoData | No data | Aucune donnée | translated |
| Ok | Ok | OK | translated |
| Optional | (optional) | (facultatif) | translated |
| OtpInvalid | Invalid code | Code non valide | translated |
| OtpPosition | Position {0} of {1} | Position {0} sur {1} | translated |
| Required | (required) | (obligatoire) | translated |
| Reset | Reset | Réinitialiser | translated |
| Save | Save | Enregistrer | translated |
| ShowPassword | Show password | Afficher le mot de passe | translated |
| Submit | Submit | Envoyer | translated |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0} est obligatoire. | translated |
| InvalidEmail | Enter a valid email address for {0}. | Saisissez une adresse e-mail valide pour {0}. | translated |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} doit contenir entre {1} et {2} caractères. | translated |
| InvalidRange | {0} must be between {1} and {2}. | {0} doit être compris entre {1} et {2}. | translated |
| InvalidUrl | Enter a valid URL for {0}. | Saisissez une URL valide pour {0}. | translated |
| InvalidValue | Enter a valid value for {0}. | Saisissez une valeur valide pour {0}. | translated |

### AtomUI.Desktop.Controls.I18n.FrFR

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Diminuer | translated |
| Increase | Increase | Augmenter | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Mois | translated |
| Week | Week | Semaine | translated |
| Year | Year | Année | translated |
| YearSuffix | `(empty string)` | `(empty string)` | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Saisissez une date conforme au format et aux limites. | translated |
| Now | Now | Maintenant | translated |
| Today | Today | Aujourd'hui | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Choisir un mois ou une année | translated |
| NextPage | Next page | Page suivante | translated |
| NextPeriod | Next period | Période suivante | translated |
| PreviousPage | Previous page | Page précédente | translated |
| PreviousPeriod | Previous period | Période précédente | translated |
| Today | Today | Aujourd'hui | translated |
| Week | Week | Semaine | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Abandonner | translated |
| Apply | Apply | Appliquer | translated |
| Cancel | Cancel | Annuler | translated |
| Close | Close | Fermer | translated |
| Discard | Discard | Ignorer les modifications | translated |
| Help | Help | Aide | translated |
| Ignore | Ignore | Ignorer | translated |
| No | No | Non | translated |
| NoToAll | No to All | Non à tout | translated |
| Ok | OK | OK | translated |
| Open | Open | Ouvrir | translated |
| Reload | Reload | Recharger | translated |
| Reset | Reset | Réinitialiser | translated |
| RestoreDefaults | Restore Defaults | Rétablir les valeurs par défaut | translated |
| Retry | Retry | Réessayer | translated |
| Save | Save | Enregistrer | translated |
| SaveAll | Save All | Tout enregistrer | translated |
| Yes | Yes | Oui | translated |
| YesToAll | Yes to All | Oui à tout | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Échec du chargement de l'image | translated |
| Preview | Preview | Aperçu | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Rechercher | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Aller à | translated |
| NextPageText | Next Page | Page suivante | translated |
| NextPagesTextFormat | Next {0} Pages | {0} pages suivantes | translated |
| PageText | Page | Page | translated |
| PreviousPageText | Previous Page | Page précédente | translated |
| PreviousPagesTextFormat | Previous {0} Pages | {0} pages précédentes | translated |
| TotalInfoFormat | Total ${Total} items | ${Total} éléments au total | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | Code QR expiré | translated |
| Refresh | Refresh | Actualiser | translated |
| Scanned | Scanned | Scanné | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Fermer l’onglet | translated |
| CloseAbove | Close Tabs Above | Fermer les onglets au-dessus | translated |
| CloseAll | Close All Tabs | Fermer tous les onglets | translated |
| CloseBelow | Close Tabs Below | Fermer les onglets en dessous | translated |
| CloseLeft | Close Tabs to the Left | Fermer les onglets à gauche | translated |
| CloseOthers | Close Other Tabs | Fermer les autres onglets | translated |
| CloseRight | Close Tabs to the Right | Fermer les onglets à droite | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | AM | translated |
| InvalidTime | Enter a time that matches the format, step and limits. | Saisissez une heure conforme au format, au pas et aux limites. | translated |
| Now | Now | Maintenant | translated |
| PMText | PM | PM | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Terminer | translated |
| Next | Next | Suivant | translated |
| Previous | Previous | Précédent | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Tout désélectionner | translated |
| InvertSelectCurrentPage | invert current page | Inverser la sélection de la page | translated |
| Item | item | élément | translated |
| Items | items | éléments | translated |
| RemoveAll | remove all data | Tout supprimer | translated |
| RemoveCurrentPage | remove current page | Supprimer la page actuelle | translated |
| SelectAll | select all data | Tout sélectionner | translated |
| SelectCurrentPage | select current page | Sélectionner la page actuelle | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Télécharger le fichier | translated |
| DragUploadHead | Click or drag file to this area to upload | Cliquez ou faites glisser un fichier dans cette zone pour l'importer | translated |
| Preview | Preview file | Aperçu du fichier | translated |
| Queued | Queued... | En attente... | translated |
| Ready | Waiting to upload | Prêt à importer | translated |
| Rejected | Not accepted | Non accepté | translated |
| Remove | Remove file | Supprimer le fichier | translated |
| Retry | Retry upload | Réessayer l'importation | translated |
| SourceReleased | Select the file again to upload it. | Sélectionnez à nouveau le fichier pour l'importer. | translated |
| UploadFailed | Upload failed | Échec de l'importation | translated |
| Uploading | Uploading... | Importation en cours... | translated |

### AtomUI.Desktop.Controls.DataGrid.I18n.FrFR

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Cliquer pour trier par ordre croissant | translated |
| CancelConfirmText | Sure to cancel? | Voulez-vous vraiment annuler ? | translated |
| CancelTooltip | Click to cancel sorting | Cliquer pour annuler le tri | translated |
| DeleteConfirmText | Sure to delete? | Voulez-vous vraiment supprimer ? | translated |
| DescendTooltip | Click to sort descending | Cliquer pour trier par ordre décroissant | translated |
| Operating | Operation in progress, please wait. | Opération en cours, veuillez patienter. | translated |
| SelectAllFilterItems | Select all items | Sélectionner tous les éléments | translated |

### AtomUI.Desktop.Controls.ColorPicker.I18n.FrFR

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Annuler | translated |
| Confirm | Confirm | Confirmer | translated |
| EmptyColorText | Transparent | Transparent | translated |
