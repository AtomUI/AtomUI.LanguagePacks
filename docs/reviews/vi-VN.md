# Vietnamese (vi-VN) translation review

Language tag: `vi-VN` · Package suffix: `ViVN` · Text direction: left-to-right

## Review status

- 2026-12-21: Initial AI-generated translations recorded as `translated` before human review.
- References: the English source, AtomUI zh-CN and pt-BR translations, Ant Design locale conventions and CLDR.
- See the review log below for the approved version and scope.

## Glossary and decisions

| English | vi-VN | Note |
|---|---|---|
| Cancel / Abort | Hủy / Dừng thao tác | Abort stops the operation in progress. |
| AM / PM | SA / CH | CLDR vi markers. |
| item / items | mục / mục | No plural. |
| Remove current page | Loại bỏ các mục trên trang này | Transfer removes items on the current page from the target list. |

## Review log

| Date | Reviewer | Scope | Result |
|---|---|---|---|
| 2026-12-31 | qinware | 6.4.2 · All 114 units in 18 catalogs across four modules | Approved after human review |

<!-- generated: scripts/review_report.py — edits below this line are overwritten -->

Units: 114 (final 114).

## Checklist

### AtomUI.Controls.I18n.ViVN

Catalog: `AtomUI.Controls.Localization.CommonLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Hủy | final |
| Clear | Clear | Xóa | final |
| Close | Close | Đóng | final |
| Delete | Delete | Xóa | final |
| Edit | Edit | Chỉnh sửa | final |
| HidePassword | Hide password | Ẩn mật khẩu | final |
| Loading | Loading | Đang tải | final |
| NoData | No data | Không có dữ liệu | final |
| Ok | Ok | OK | final |
| Optional | (optional) | (không bắt buộc) | final |
| OtpInvalid | Invalid code | Mã không hợp lệ | final |
| OtpPosition | Position {0} of {1} | Vị trí {0} trên {1} | final |
| Required | (required) | (bắt buộc) | final |
| Reset | Reset | Đặt lại | final |
| Save | Save | Lưu | final |
| ShowPassword | Show password | Hiện mật khẩu | final |
| Submit | Submit | Gửi | final |

Catalog: `AtomUI.Controls.Localization.FormLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| FieldRequired | {0} is required. | Bạn phải điền vào trường “{0}”. | final |
| InvalidEmail | Enter a valid email address for {0}. | Nhập địa chỉ email hợp lệ cho {0}. | final |
| InvalidLength | {0} must be between {1} and {2} characters. | {0} phải có từ {1} đến {2} ký tự. | final |
| InvalidRange | {0} must be between {1} and {2}. | {0} phải nằm trong khoảng từ {1} đến {2}. | final |
| InvalidUrl | Enter a valid URL for {0}. | Nhập URL hợp lệ cho {0}. | final |
| InvalidValue | Enter a valid value for {0}. | Nhập giá trị hợp lệ cho {0}. | final |

### AtomUI.Desktop.Controls.I18n.ViVN

Catalog: `AtomUI.Desktop.Controls.Localization.ButtonSpinnerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Decrease | Decrease | Giảm | final |
| Increase | Increase | Tăng | final |

Catalog: `AtomUI.Desktop.Controls.Localization.CalendarControlLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Month | Month | Tháng | final |
| Week | Week | Tuần | final |
| Year | Year | Năm | final |
| YearSuffix | `(empty string)` | `(empty string)` | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DatePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| InvalidDate | Enter a date that matches the format and limits. | Nhập ngày đúng định dạng và trong giới hạn cho phép. | final |
| Now | Now | Bây giờ | final |
| Today | Today | Hôm nay | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DateViewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ChoosePeriod | Choose month or year | Chọn tháng hoặc năm | final |
| NextPage | Next page | Trang sau | final |
| NextPeriod | Next period | Kỳ sau | final |
| PreviousPage | Previous page | Trang trước | final |
| PreviousPeriod | Previous period | Kỳ trước | final |
| Today | Today | Hôm nay | final |
| Week | Week | Tuần | final |

Catalog: `AtomUI.Desktop.Controls.Localization.DialogLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Abort | Abort | Dừng thao tác | final |
| Apply | Apply | Áp dụng | final |
| Cancel | Cancel | Hủy | final |
| Close | Close | Đóng | final |
| Discard | Discard | Bỏ các thay đổi | final |
| Help | Help | Trợ giúp | final |
| Ignore | Ignore | Bỏ qua | final |
| No | No | Không | final |
| NoToAll | No to All | Không với tất cả | final |
| Ok | OK | OK | final |
| Open | Open | Mở | final |
| Reload | Reload | Tải lại | final |
| Reset | Reset | Đặt lại | final |
| RestoreDefaults | Restore Defaults | Khôi phục mặc định | final |
| Retry | Retry | Thử lại | final |
| Save | Save | Lưu | final |
| SaveAll | Save All | Lưu tất cả | final |
| Yes | Yes | Có | final |
| YesToAll | Yes to All | Có với tất cả | final |

Catalog: `AtomUI.Desktop.Controls.Localization.ImagePreviewerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| ImageLoadFailed | Image load failed | Không tải được hình ảnh | final |
| Preview | Preview | Xem trước | final |

Catalog: `AtomUI.Desktop.Controls.Localization.SearchEditLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Search | Search | Tìm kiếm | final |

Catalog: `AtomUI.Desktop.Controls.Localization.PaginationLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| JumpToText | Go to | Đến | final |
| NextPageText | Next Page | Trang sau | final |
| NextPagesTextFormat | Next {0} Pages | {0} trang sau | final |
| PageText | Page | Trang | final |
| PreviousPageText | Previous Page | Trang trước | final |
| PreviousPagesTextFormat | Previous {0} Pages | {0} trang trước | final |
| TotalInfoFormat | Total ${Total} items | Tổng cộng ${Total} mục | final |

Catalog: `AtomUI.Desktop.Controls.Localization.QRCodeLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Expired | QR code expired | Mã QR đã hết hạn | final |
| Refresh | Refresh | Làm mới | final |
| Scanned | Scanned | Đã quét | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TabMenuLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Close | Close Tab | Đóng thẻ | final |
| CloseAbove | Close Tabs Above | Đóng các thẻ phía trên | final |
| CloseAll | Close All Tabs | Đóng tất cả các thẻ | final |
| CloseBelow | Close Tabs Below | Đóng các thẻ phía dưới | final |
| CloseLeft | Close Tabs to the Left | Đóng các thẻ bên trái | final |
| CloseOthers | Close Other Tabs | Đóng các thẻ khác | final |
| CloseRight | Close Tabs to the Right | Đóng các thẻ bên phải | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TimePickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AMText | AM | SA | final |
| InvalidTime | Enter a time that matches the format, step and limits. | Nhập giờ theo đúng định dạng, khoảng thời gian và giới hạn cho phép. | final |
| Now | Now | Bây giờ | final |
| PMText | PM | CH | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TourLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Finish | Finish | Hoàn tất | final |
| Next | Next | Tiếp | final |
| Previous | Previous | Trước | final |

Catalog: `AtomUI.Desktop.Controls.Localization.TransferLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| DeSelectAll | deselect all data | Bỏ chọn tất cả | final |
| InvertSelectCurrentPage | invert current page | Đảo ngược lựa chọn trên trang này | final |
| Item | item | mục | final |
| Items | items | mục | final |
| RemoveAll | remove all data | Loại bỏ tất cả các mục | final |
| RemoveCurrentPage | remove current page | Loại bỏ các mục trên trang này | final |
| SelectAll | select all data | Chọn tất cả | final |
| SelectCurrentPage | select current page | Chọn tất cả các mục trên trang này | final |

Catalog: `AtomUI.Desktop.Controls.Localization.UploadLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Download | Download file | Tải xuống tệp | final |
| DragUploadHead | Click or drag file to this area to upload | Nhấp vào đây hoặc kéo tệp vào vùng này để tải lên. | final |
| Preview | Preview file | Xem trước tệp | final |
| Queued | Queued... | Trong hàng đợi… | final |
| Ready | Waiting to upload | Chờ tải lên | final |
| Rejected | Not accepted | Không được chấp nhận | final |
| Remove | Remove file | Gỡ tệp khỏi danh sách | final |
| Retry | Retry upload | Thử tải lại tệp lên | final |
| SourceReleased | Select the file again to upload it. | Hãy chọn lại tệp để tải lên. | final |
| UploadFailed | Upload failed | Tải lên thất bại | final |
| Uploading | Uploading... | Đang tải lên… | final |

### AtomUI.Desktop.Controls.DataGrid.I18n.ViVN

Catalog: `AtomUI.Desktop.Controls.Localization.DataGridLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| AscendTooltip | Click to sort ascending | Nhấp để sắp xếp tăng dần | final |
| CancelConfirmText | Sure to cancel? | Bạn có chắc chắn muốn hủy không? | final |
| CancelTooltip | Click to cancel sorting | Nhấp để hủy sắp xếp | final |
| DeleteConfirmText | Sure to delete? | Bạn có chắc chắn muốn xóa không? | final |
| DescendTooltip | Click to sort descending | Nhấp để sắp xếp giảm dần | final |
| Operating | Operation in progress, please wait. | Đang xử lý, vui lòng đợi. | final |
| SelectAllFilterItems | Select all items | Chọn tất cả các mục | final |

### AtomUI.Desktop.Controls.ColorPicker.I18n.ViVN

Catalog: `AtomUI.Desktop.Controls.Localization.ColorPickerLangResourceKind`

| Key | English source | Target | State |
|---|---|---|---|
| Cancel | Cancel | Hủy | final |
| Confirm | Confirm | Xác nhận | final |
| EmptyColorText | Transparent | Trong suốt | final |
