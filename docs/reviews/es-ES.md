# Spanish (Spain) (es-ES) translation review

Language tag: `es-ES` · Package suffix: `EsES` · Text direction: left-to-right

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | es-ES | Note |
|---|---|---|
| OK | Aceptar | Spain Spanish dialog convention. |
| Address | tú | Informal address (`Introduce`, `Haz clic`), as in current Spain Spanish UI style. |
| AM / PM | a. m. / p. m. | CLDR es-ES markers. |
| Form messages | El campo «{0}» es obligatorio. | The adjective agrees with campo, regardless of the field label. |
| Remove current page | Quitar los elementos de esta página | Transfer removes items on the current page from the target list. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.EsES

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Cancelar | final |
| Clear | Clear | Borrar | final |
| Close | Close | Cerrar | final |
| Delete | Delete | Eliminar | final |
| Edit | Edit | Editar | final |
| HidePassword | Hide password | Ocultar contraseña | final |
| Loading | Loading | Cargando | final |
| NoData | No data | No hay datos | final |
| Ok | Ok | Aceptar | final |
| Optional | (optional) | (opcional) | final |
| OtpInvalid | Invalid code | Código no válido | final |
| OtpPosition | Position {0} of {1} | Posición {0} de {1} | final |
| Required | (required) | (obligatorio) | final |
| Reset | Reset | Restablecer | final |
| Save | Save | Guardar | final |
| ShowPassword | Show password | Mostrar contraseña | final |
| Submit | Submit | Enviar | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | El campo «{0}» es obligatorio. | final |
| InvalidEmail | Enter a valid email address for {0}. | Introduce una dirección de correo electrónico válida para {0}. | final |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} debe tener entre {1} y {2} caracteres. | final |
| InvalidRange | {0} must be between {1} and {2}. | {0} debe estar entre {1} y {2}. | final |
| InvalidUrl | Enter a valid URL for {0}. | Introduce una URL válida para {0}. | final |
| InvalidValue | Enter a valid value for {0}. | Introduce un valor válido para {0}. | final |

### AtomUI.Desktop.Controls.I18n.EsES

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Disminuir | final |
| Increase | Increase | Aumentar | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Mes | final |
| Week | Week | Semana | final |
| Year | Year | Año | final |
| YearSuffix | `(empty string)` | `(empty string)` | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Introduce una fecha con el formato indicado y dentro del intervalo permitido. | final |
| Now | Now | Ahora | final |
| Today | Today | Hoy | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Elegir mes o año | final |
| NextPage | Next page | Página siguiente | final |
| NextPeriod | Next period | Periodo siguiente | final |
| PreviousPage | Previous page | Página anterior | final |
| PreviousPeriod | Previous period | Periodo anterior | final |
| Today | Today | Hoy | final |
| Week | Week | Semana | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Interrumpir | final |
| Apply | Apply | Aplicar | final |
| Cancel | Cancel | Cancelar | final |
| Close | Close | Cerrar | final |
| Discard | Discard | Descartar | final |
| Help | Help | Ayuda | final |
| Ignore | Ignore | Omitir | final |
| No | No | No | final |
| NoToAll | No to All | No a todo | final |
| Ok | OK | Aceptar | final |
| Open | Open | Abrir | final |
| Reload | Reload | Volver a cargar | final |
| Reset | Reset | Restablecer | final |
| RestoreDefaults | Restore Defaults | Restaurar valores predeterminados | final |
| Retry | Retry | Reintentar | final |
| Save | Save | Guardar | final |
| SaveAll | Save All | Guardar todo | final |
| Yes | Yes | Sí | final |
| YesToAll | Yes to All | Sí a todo | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | No se pudo cargar la imagen | final |
| Preview | Preview | Vista previa | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Buscar | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Ir a | final |
| NextPageText | Next Page | Página siguiente | final |
| NextPagesTextFormat | Next {0} Pages | {0} páginas siguientes | final |
| PageText | Page | Página | final |
| PreviousPageText | Previous Page | Página anterior | final |
| PreviousPagesTextFormat | Previous {0} Pages | {0} páginas anteriores | final |
| TotalInfoFormat | Total ${Total} items | Total de elementos: ${Total} | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | Código QR caducado | final |
| Refresh | Refresh | Actualizar | final |
| Scanned | Scanned | Escaneado | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Cerrar pestaña | final |
| CloseAbove | Close Tabs Above | Cerrar las pestañas de arriba | final |
| CloseAll | Close All Tabs | Cerrar todas las pestañas | final |
| CloseBelow | Close Tabs Below | Cerrar las pestañas de abajo | final |
| CloseLeft | Close Tabs to the Left | Cerrar las pestañas de la izquierda | final |
| CloseOthers | Close Other Tabs | Cerrar las demás pestañas | final |
| CloseRight | Close Tabs to the Right | Cerrar las pestañas de la derecha | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | a. m. | final |
| InvalidTime | Enter a time that matches the format, step and limits. | Introduce una hora que respete el formato, los incrementos y los límites indicados. | final |
| Now | Now | Ahora | final |
| PMText | PM | p. m. | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Finalizar | final |
| Next | Next | Siguiente | final |
| Previous | Previous | Anterior | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Deseleccionar todo | final |
| InvertSelectCurrentPage | invert current page | Invertir la selección de esta página | final |
| Item | item | elemento | final |
| Items | items | elementos | final |
| RemoveAll | remove all data | Quitar todo | final |
| RemoveCurrentPage | remove current page | Quitar los elementos de esta página | final |
| SelectAll | select all data | Seleccionar todo | final |
| SelectCurrentPage | select current page | Seleccionar todo en esta página | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Descargar archivo | final |
| DragUploadHead | Click or drag file to this area to upload | Haz clic aquí o arrastra un archivo a esta zona para subirlo. | final |
| Preview | Preview file | Vista previa del archivo | final |
| Queued | Queued... | En cola… | final |
| Ready | Waiting to upload | Pendiente de subida | final |
| Rejected | Not accepted | No aceptado | final |
| Remove | Remove file | Quitar archivo | final |
| Retry | Retry upload | Reintentar la subida | final |
| SourceReleased | Select the file again to upload it. | Vuelve a seleccionar el archivo para subirlo. | final |
| UploadFailed | Upload failed | Error al subir el archivo | final |
| Uploading | Uploading... | Subiendo… | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.EsES

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Haz clic para ordenar de forma ascendente | final |
| CancelConfirmText | Sure to cancel? | ¿Seguro que quieres cancelar? | final |
| CancelTooltip | Click to cancel sorting | Haz clic para cancelar la ordenación | final |
| DeleteConfirmText | Sure to delete? | ¿Seguro que quieres eliminar? | final |
| DescendTooltip | Click to sort descending | Haz clic para ordenar de forma descendente | final |
| Operating | Operation in progress, please wait. | Operación en curso. Espera un momento, por favor. | final |
| SelectAllFilterItems | Select all items | Seleccionar todos los elementos | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.EsES

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Cancelar | final |
| Confirm | Confirm | Confirmar | final |
| EmptyColorText | Transparent | Transparente | final |
