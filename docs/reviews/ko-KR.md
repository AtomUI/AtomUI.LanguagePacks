# Korean (ko-KR) translation review

Language tag: `ko-KR` · Package suffix: `KoKR` · Text direction: left-to-right

## Review status

- 2026-12-21: AI-generated first translation of all units, state `translated`. Not reviewed by a native speaker.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- Promote a unit to `final` only after human review. The release workflow requires every unit to be `final`.

## Glossary and decisions

| English | ko-KR | Note |
|---|---|---|
| OK | 확인 | Ant Design ko_KR convention for confirm buttons. |
| Year suffix | 년 | Appended after the year number, as in Ant Design `YYYY년`. |
| Form messages | {0} 항목은 … | `항목은` avoids the 은/는 particle choice that depends on the label's final consonant. |
| item / items (Transfer) | 개 / 개 | Counter suffix after the number; no plural. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (translated 114).

## Checklist

### AtomUI.Controls.I18n.KoKR

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | 취소 | translated |
| Clear | Clear | 지우기 | translated |
| Close | Close | 닫기 | translated |
| Delete | Delete | 삭제 | translated |
| Edit | Edit | 편집 | translated |
| HidePassword | Hide password | 비밀번호 숨기기 | translated |
| Loading | Loading | 불러오는 중 | translated |
| NoData | No data | 데이터 없음 | translated |
| Ok | Ok | 확인 | translated |
| Optional | (optional) | (선택) | translated |
| OtpInvalid | Invalid code | 유효하지 않은 코드입니다 | translated |
| OtpPosition | Position {0} of {1} | 총 {1}자리 중 {0}번째 자리 | translated |
| Required | (required) | (필수) | translated |
| Reset | Reset | 초기화 | translated |
| Save | Save | 저장 | translated |
| ShowPassword | Show password | 비밀번호 표시 | translated |
| Submit | Submit | 제출 | translated |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0} 항목은 필수입니다. | translated |
| InvalidEmail | Enter a valid email address for {0}. | {0} 항목에 올바른 이메일 주소를 입력하세요. | translated |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} 항목은 {1}~{2}자여야 합니다. | translated |
| InvalidRange | {0} must be between {1} and {2}. | {0} 항목은 {1}에서 {2} 사이여야 합니다. | translated |
| InvalidUrl | Enter a valid URL for {0}. | {0} 항목에 올바른 URL을 입력하세요. | translated |
| InvalidValue | Enter a valid value for {0}. | {0} 항목에 올바른 값을 입력하세요. | translated |

### AtomUI.Desktop.Controls.I18n.KoKR

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | 감소 | translated |
| Increase | Increase | 증가 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | 월 | translated |
| Week | Week | 주 | translated |
| Year | Year | 년 | translated |
| YearSuffix | `(empty string)` | 년 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | 형식과 범위에 맞는 날짜를 입력하세요. | translated |
| Now | Now | 지금 | translated |
| Today | Today | 오늘 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | 월 또는 연도 선택 | translated |
| NextPage | Next page | 다음 페이지 | translated |
| NextPeriod | Next period | 다음 기간 | translated |
| PreviousPage | Previous page | 이전 페이지 | translated |
| PreviousPeriod | Previous period | 이전 기간 | translated |
| Today | Today | 오늘 | translated |
| Week | Week | 주 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | 중단 | translated |
| Apply | Apply | 적용 | translated |
| Cancel | Cancel | 취소 | translated |
| Close | Close | 닫기 | translated |
| Discard | Discard | 버리기 | translated |
| Help | Help | 도움말 | translated |
| Ignore | Ignore | 무시 | translated |
| No | No | 아니요 | translated |
| NoToAll | No to All | 모두 아니요 | translated |
| Ok | OK | 확인 | translated |
| Open | Open | 열기 | translated |
| Reload | Reload | 다시 불러오기 | translated |
| Reset | Reset | 초기화 | translated |
| RestoreDefaults | Restore Defaults | 기본값 복원 | translated |
| Retry | Retry | 다시 시도 | translated |
| Save | Save | 저장 | translated |
| SaveAll | Save All | 모두 저장 | translated |
| Yes | Yes | 예 | translated |
| YesToAll | Yes to All | 모두 예 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | 이미지를 불러오지 못했습니다 | translated |
| Preview | Preview | 미리 보기 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | 검색 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | 이동 | translated |
| NextPageText | Next Page | 다음 페이지 | translated |
| NextPagesTextFormat | Next {0} Pages | 다음 {0}페이지 | translated |
| PageText | Page | 페이지 | translated |
| PreviousPageText | Previous Page | 이전 페이지 | translated |
| PreviousPagesTextFormat | Previous {0} Pages | 이전 {0}페이지 | translated |
| TotalInfoFormat | Total ${Total} items | 총 ${Total}개 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | QR 코드가 만료되었습니다 | translated |
| Refresh | Refresh | 새로 고침 | translated |
| Scanned | Scanned | 스캔됨 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | 탭 닫기 | translated |
| CloseAbove | Close Tabs Above | 위쪽 탭 닫기 | translated |
| CloseAll | Close All Tabs | 모든 탭 닫기 | translated |
| CloseBelow | Close Tabs Below | 아래쪽 탭 닫기 | translated |
| CloseLeft | Close Tabs to the Left | 왼쪽 탭 닫기 | translated |
| CloseOthers | Close Other Tabs | 다른 탭 닫기 | translated |
| CloseRight | Close Tabs to the Right | 오른쪽 탭 닫기 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | 오전 | translated |
| InvalidTime | Enter a time that matches the format, step and limits. | 형식, 간격, 범위에 맞는 시간을 입력하세요. | translated |
| Now | Now | 지금 | translated |
| PMText | PM | 오후 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | 완료 | translated |
| Next | Next | 다음 | translated |
| Previous | Previous | 이전 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | 전체 선택 해제 | translated |
| InvertSelectCurrentPage | invert current page | 현재 페이지 선택 반전 | translated |
| Item | item | 개 | translated |
| Items | items | 개 | translated |
| RemoveAll | remove all data | 전체 삭제 | translated |
| RemoveCurrentPage | remove current page | 현재 페이지 삭제 | translated |
| SelectAll | select all data | 전체 선택 | translated |
| SelectCurrentPage | select current page | 현재 페이지 선택 | translated |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | 파일 다운로드 | translated |
| DragUploadHead | Click or drag file to this area to upload | 이 영역을 클릭하거나 파일을 끌어 놓아 업로드하세요 | translated |
| Preview | Preview file | 파일 미리 보기 | translated |
| Queued | Queued... | 대기 중... | translated |
| Ready | Waiting to upload | 업로드 대기 | translated |
| Rejected | Not accepted | 허용되지 않음 | translated |
| Remove | Remove file | 파일 삭제 | translated |
| Retry | Retry upload | 업로드 다시 시도 | translated |
| SourceReleased | Select the file again to upload it. | 업로드하려면 파일을 다시 선택하세요. | translated |
| UploadFailed | Upload failed | 업로드 실패 | translated |
| Uploading | Uploading... | 업로드 중... | translated |

### AtomUI.Desktop.Controls.DataGrid.I18n.KoKR

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | 클릭하여 오름차순 정렬 | translated |
| CancelConfirmText | Sure to cancel? | 취소하시겠습니까? | translated |
| CancelTooltip | Click to cancel sorting | 클릭하여 정렬 취소 | translated |
| DeleteConfirmText | Sure to delete? | 삭제하시겠습니까? | translated |
| DescendTooltip | Click to sort descending | 클릭하여 내림차순 정렬 | translated |
| Operating | Operation in progress, please wait. | 작업 중입니다. 잠시 기다려 주세요. | translated |
| SelectAllFilterItems | Select all items | 모든 항목 선택 | translated |

### AtomUI.Desktop.Controls.ColorPicker.I18n.KoKR

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | 취소 | translated |
| Confirm | Confirm | 확인 | translated |
| EmptyColorText | Transparent | 투명 | translated |
