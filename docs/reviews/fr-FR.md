# French (fr-FR) translation review

Language tag: `fr-FR` · Package suffix: `FrFR` · Text direction: left-to-right

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | fr-FR | Note |
|---|---|---|
| Question marks | … ? | Use a narrow non-breaking space before the question mark. |
| Upload | Importer | Microsoft French style; Ant Design fr_FR uses `Téléverser`/`Envoyer` in places. |
| Discard | Ignorer les modifications | Distinguished from Ignore (`Ignorer`). |
| Form messages | La valeur du champ « {0} » | Use valeur as the subject when the adjective needs gender agreement. |
| Remove current page | Retirer les éléments de cette page | Transfer removes items on the current page from the target list. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.FrFR

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Annuler | final |
| Clear | Clear | Effacer | final |
| Close | Close | Fermer | final |
| Delete | Delete | Supprimer | final |
| Edit | Edit | Modifier | final |
| HidePassword | Hide password | Masquer le mot de passe | final |
| Loading | Loading | Chargement | final |
| NoData | No data | Aucune donnée | final |
| Ok | Ok | OK | final |
| Optional | (optional) | (facultatif) | final |
| OtpInvalid | Invalid code | Code non valide | final |
| OtpPosition | Position {0} of {1} | Position {0} sur {1} | final |
| Required | (required) | (obligatoire) | final |
| Reset | Reset | Réinitialiser | final |
| Save | Save | Enregistrer | final |
| ShowPassword | Show password | Afficher le mot de passe | final |
| Submit | Submit | Envoyer | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0} est obligatoire. | final |
| InvalidEmail | Enter a valid email address for {0}. | Saisissez une adresse e-mail valide pour {0}. | final |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} doit contenir entre {1} et {2} caractères. | final |
| InvalidRange | {0} must be between {1} and {2}. | La valeur du champ « {0} » doit être comprise entre {1} et {2}. | final |
| InvalidUrl | Enter a valid URL for {0}. | Saisissez une URL valide pour {0}. | final |
| InvalidValue | Enter a valid value for {0}. | Saisissez une valeur valide pour {0}. | final |

### AtomUI.Desktop.Controls.I18n.FrFR

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Diminuer | final |
| Increase | Increase | Augmenter | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Mois | final |
| Week | Week | Semaine | final |
| Year | Year | Année | final |
| YearSuffix | `(empty string)` | `(empty string)` | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Saisissez une date au format demandé dans la plage autorisée. | final |
| Now | Now | Maintenant | final |
| Today | Today | Aujourd’hui | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Choisir un mois ou une année | final |
| NextPage | Next page | Page suivante | final |
| NextPeriod | Next period | Période suivante | final |
| PreviousPage | Previous page | Page précédente | final |
| PreviousPeriod | Previous period | Période précédente | final |
| Today | Today | Aujourd’hui | final |
| Week | Week | Semaine | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Abandonner | final |
| Apply | Apply | Appliquer | final |
| Cancel | Cancel | Annuler | final |
| Close | Close | Fermer | final |
| Discard | Discard | Ignorer les modifications | final |
| Help | Help | Aide | final |
| Ignore | Ignore | Ignorer | final |
| No | No | Non | final |
| NoToAll | No to All | Non à tout | final |
| Ok | OK | OK | final |
| Open | Open | Ouvrir | final |
| Reload | Reload | Recharger | final |
| Reset | Reset | Réinitialiser | final |
| RestoreDefaults | Restore Defaults | Rétablir les valeurs par défaut | final |
| Retry | Retry | Réessayer | final |
| Save | Save | Enregistrer | final |
| SaveAll | Save All | Tout enregistrer | final |
| Yes | Yes | Oui | final |
| YesToAll | Yes to All | Oui à tout | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Échec du chargement de l’image | final |
| Preview | Preview | Aperçu | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Rechercher | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Aller à | final |
| NextPageText | Next Page | Page suivante | final |
| NextPagesTextFormat | Next {0} Pages | {0} pages suivantes | final |
| PageText | Page | Page | final |
| PreviousPageText | Previous Page | Page précédente | final |
| PreviousPagesTextFormat | Previous {0} Pages | {0} pages précédentes | final |
| TotalInfoFormat | Total ${Total} items | Nombre total d’éléments : ${Total} | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | Code QR expiré | final |
| Refresh | Refresh | Actualiser | final |
| Scanned | Scanned | Scanné | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Fermer l’onglet | final |
| CloseAbove | Close Tabs Above | Fermer les onglets au-dessus | final |
| CloseAll | Close All Tabs | Fermer tous les onglets | final |
| CloseBelow | Close Tabs Below | Fermer les onglets en dessous | final |
| CloseLeft | Close Tabs to the Left | Fermer les onglets à gauche | final |
| CloseOthers | Close Other Tabs | Fermer les autres onglets | final |
| CloseRight | Close Tabs to the Right | Fermer les onglets à droite | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | AM | final |
| InvalidTime | Enter a time that matches the format, step and limits. | Saisissez une heure en respectant le format, le pas de temps et les limites indiqués. | final |
| Now | Now | Maintenant | final |
| PMText | PM | PM | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Terminer | final |
| Next | Next | Suivant | final |
| Previous | Previous | Précédent | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Tout désélectionner | final |
| InvertSelectCurrentPage | invert current page | Inverser la sélection sur cette page | final |
| Item | item | élément | final |
| Items | items | éléments | final |
| RemoveAll | remove all data | Tout retirer | final |
| RemoveCurrentPage | remove current page | Retirer les éléments de cette page | final |
| SelectAll | select all data | Tout sélectionner | final |
| SelectCurrentPage | select current page | Tout sélectionner sur cette page | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Télécharger le fichier | final |
| DragUploadHead | Click or drag file to this area to upload | Cliquez ici ou faites glisser un fichier dans cette zone pour l’importer. | final |
| Preview | Preview file | Aperçu du fichier | final |
| Queued | Queued... | Dans la file d’attente… | final |
| Ready | Waiting to upload | En attente d’importation | final |
| Rejected | Not accepted | Non accepté | final |
| Remove | Remove file | Retirer le fichier de la liste | final |
| Retry | Retry upload | Réessayer l’importation | final |
| SourceReleased | Select the file again to upload it. | Sélectionnez à nouveau le fichier pour l’importer. | final |
| UploadFailed | Upload failed | Échec de l’importation | final |
| Uploading | Uploading... | Importation en cours… | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.FrFR

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Cliquez pour trier par ordre croissant | final |
| CancelConfirmText | Sure to cancel? | Voulez-vous vraiment annuler ? | final |
| CancelTooltip | Click to cancel sorting | Cliquez pour annuler le tri | final |
| DeleteConfirmText | Sure to delete? | Voulez-vous vraiment supprimer cet élément ? | final |
| DescendTooltip | Click to sort descending | Cliquez pour trier par ordre décroissant | final |
| Operating | Operation in progress, please wait. | Opération en cours, veuillez patienter. | final |
| SelectAllFilterItems | Select all items | Sélectionner tous les éléments | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.FrFR

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Annuler | final |
| Confirm | Confirm | Confirmer | final |
| EmptyColorText | Transparent | Transparent | final |
