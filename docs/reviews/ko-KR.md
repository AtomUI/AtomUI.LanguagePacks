# Korean (ko-KR) translation review

Language tag: `ko-KR` · Package suffix: `KoKR` · Text direction: left-to-right

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | ko-KR | Note |
|---|---|---|
| OK | 확인 | Ant Design ko_KR convention for confirm buttons. |
| Year suffix | 년 | Appended after the year number, as in Ant Design `YYYY년`. |
| Form messages | {0} 항목은 … | `항목은` avoids the 은/는 particle choice that depends on the label's final consonant. |
| item / items (Transfer) | 개 / 개 | Counter suffix after the number; no plural. |
| Remove current page | 현재 페이지의 항목 제거 | Transfer removes items on the current page from the target list. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.KoKR

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | 취소 | final |
| Clear | Clear | 지우기 | final |
| Close | Close | 닫기 | final |
| Delete | Delete | 삭제 | final |
| Edit | Edit | 편집 | final |
| HidePassword | Hide password | 비밀번호 숨기기 | final |
| Loading | Loading | 불러오는 중 | final |
| NoData | No data | 데이터 없음 | final |
| Ok | Ok | 확인 | final |
| Optional | (optional) | (선택) | final |
| OtpInvalid | Invalid code | 유효하지 않은 코드입니다 | final |
| OtpPosition | Position {0} of {1} | 총 {1}자리 중 {0}번째 자리 | final |
| Required | (required) | (필수) | final |
| Reset | Reset | 초기화 | final |
| Save | Save | 저장 | final |
| ShowPassword | Show password | 비밀번호 표시 | final |
| Submit | Submit | 제출 | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | {0} 항목은 필수입니다. | final |
| InvalidEmail | Enter a valid email address for {0}. | {0} 항목에 올바른 이메일 주소를 입력하세요. | final |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} 항목은 {1}~{2}자여야 합니다. | final |
| InvalidRange | {0} must be between {1} and {2}. | {0} 항목의 값은 {1}~{2} 범위에 있어야 합니다. | final |
| InvalidUrl | Enter a valid URL for {0}. | {0} 항목에 올바른 URL을 입력하세요. | final |
| InvalidValue | Enter a valid value for {0}. | {0} 항목에 올바른 값을 입력하세요. | final |

### AtomUI.Desktop.Controls.I18n.KoKR

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | 감소 | final |
| Increase | Increase | 증가 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | 월 | final |
| Week | Week | 주 | final |
| Year | Year | 년 | final |
| YearSuffix | `(empty string)` | 년 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | 형식과 범위에 맞는 날짜를 입력하세요. | final |
| Now | Now | 지금 | final |
| Today | Today | 오늘 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | 월 또는 연도 선택 | final |
| NextPage | Next page | 다음 페이지 | final |
| NextPeriod | Next period | 다음 기간 | final |
| PreviousPage | Previous page | 이전 페이지 | final |
| PreviousPeriod | Previous period | 이전 기간 | final |
| Today | Today | 오늘 | final |
| Week | Week | 주 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | 중단 | final |
| Apply | Apply | 적용 | final |
| Cancel | Cancel | 취소 | final |
| Close | Close | 닫기 | final |
| Discard | Discard | 버리기 | final |
| Help | Help | 도움말 | final |
| Ignore | Ignore | 무시 | final |
| No | No | 아니요 | final |
| NoToAll | No to All | 모두 아니요 | final |
| Ok | OK | 확인 | final |
| Open | Open | 열기 | final |
| Reload | Reload | 다시 불러오기 | final |
| Reset | Reset | 초기화 | final |
| RestoreDefaults | Restore Defaults | 기본값 복원 | final |
| Retry | Retry | 다시 시도 | final |
| Save | Save | 저장 | final |
| SaveAll | Save All | 모두 저장 | final |
| Yes | Yes | 예 | final |
| YesToAll | Yes to All | 모두 예 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | 이미지를 불러오지 못했습니다 | final |
| Preview | Preview | 미리 보기 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | 검색 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | 이동 | final |
| NextPageText | Next Page | 다음 페이지 | final |
| NextPagesTextFormat | Next {0} Pages | {0}페이지 앞으로 이동 | final |
| PageText | Page | 페이지 | final |
| PreviousPageText | Previous Page | 이전 페이지 | final |
| PreviousPagesTextFormat | Previous {0} Pages | {0}페이지 뒤로 이동 | final |
| TotalInfoFormat | Total ${Total} items | 총 ${Total}개 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | QR 코드가 만료되었습니다 | final |
| Refresh | Refresh | 새로 고침 | final |
| Scanned | Scanned | 스캔됨 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | 탭 닫기 | final |
| CloseAbove | Close Tabs Above | 위쪽 탭 닫기 | final |
| CloseAll | Close All Tabs | 모든 탭 닫기 | final |
| CloseBelow | Close Tabs Below | 아래쪽 탭 닫기 | final |
| CloseLeft | Close Tabs to the Left | 왼쪽 탭 닫기 | final |
| CloseOthers | Close Other Tabs | 다른 탭 닫기 | final |
| CloseRight | Close Tabs to the Right | 오른쪽 탭 닫기 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | 오전 | final |
| InvalidTime | Enter a time that matches the format, step and limits. | 형식, 간격, 범위에 맞는 시간을 입력하세요. | final |
| Now | Now | 지금 | final |
| PMText | PM | 오후 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | 완료 | final |
| Next | Next | 다음 | final |
| Previous | Previous | 이전 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | 전체 선택 해제 | final |
| InvertSelectCurrentPage | invert current page | 현재 페이지 선택 반전 | final |
| Item | item | 개 | final |
| Items | items | 개 | final |
| RemoveAll | remove all data | 모든 항목 제거 | final |
| RemoveCurrentPage | remove current page | 현재 페이지의 항목 제거 | final |
| SelectAll | select all data | 전체 선택 | final |
| SelectCurrentPage | select current page | 현재 페이지의 모든 항목 선택 | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | 파일 다운로드 | final |
| DragUploadHead | Click or drag file to this area to upload | 이 영역을 클릭하거나 파일을 끌어 놓아 업로드하세요 | final |
| Preview | Preview file | 파일 미리 보기 | final |
| Queued | Queued... | 업로드 순서 대기 중… | final |
| Ready | Waiting to upload | 업로드 대기 중 | final |
| Rejected | Not accepted | 허용되지 않음 | final |
| Remove | Remove file | 목록에서 파일 제거 | final |
| Retry | Retry upload | 업로드 다시 시도 | final |
| SourceReleased | Select the file again to upload it. | 업로드하려면 파일을 다시 선택하세요. | final |
| UploadFailed | Upload failed | 업로드 실패 | final |
| Uploading | Uploading... | 업로드 중… | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.KoKR

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | 클릭하여 오름차순 정렬 | final |
| CancelConfirmText | Sure to cancel? | 취소하시겠습니까? | final |
| CancelTooltip | Click to cancel sorting | 클릭하여 정렬 해제 | final |
| DeleteConfirmText | Sure to delete? | 삭제하시겠습니까? | final |
| DescendTooltip | Click to sort descending | 클릭하여 내림차순 정렬 | final |
| Operating | Operation in progress, please wait. | 작업 중입니다. 잠시 기다려 주세요. | final |
| SelectAllFilterItems | Select all items | 모든 항목 선택 | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.KoKR

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | 취소 | final |
| Confirm | Confirm | 확인 | final |
| EmptyColorText | Transparent | 투명 | final |
