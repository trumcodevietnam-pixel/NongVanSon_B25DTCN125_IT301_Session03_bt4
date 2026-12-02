# Phân tích và thiết kế: TGDĐ Sales Board CLI

## 1. Input / Output

| Chức năng | Input | Output thường | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem bảng theo thứ tự | Chọn 1 | In nhân viên theo thứ tự bảng gốc, đánh số từ 1 | Bảng rỗng: `Chưa có nhân viên nào.`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 1. Xếp hạng | Chọn 2 | In doanh số giảm dần; doanh số bằng nhau giữ thứ tự ban đầu | Không làm thay đổi bảng gốc; bảng rỗng in thông báo rỗng |
| 2. Cộng doanh số | Mã nhân viên, doanh số đơn mới (số nguyên dương) | Cộng vào doanh số và in nhân viên đã cập nhật | Mã không có: `Lỗi: Không có nhân viên <MÃ>`; số sai: `Lỗi: Doanh số phải là số nguyên dương`; dữ liệu không đổi khi lỗi |
| 2. Xóa nhân viên | Mã nhân viên | Xóa nhân viên, in thông tin và số nhân viên còn lại | Mã không có: `Lỗi: Không có nhân viên <MÃ>` |
| 3. Cao nhất / thấp nhất | Không có | In hai dòng Cao nhất và Thấp nhất; bằng nhau chọn người đứng trước | Bảng rỗng: `Chưa có nhân viên nào.` |
| 4. Đếm KPI | Ngưỡng KPI là số nguyên dương | Đếm doanh số lớn hơn hoặc bằng ngưỡng | Ngưỡng sai: `Lỗi: Ngưỡng KPI phải là số nguyên dương`; bảng rỗng in thông báo rỗng |
| 4. Trung bình | Không có | Trung bình doanh số, một chữ số thập phân và dấu phẩy, ví dụ `104,0 triệu` | Bảng rỗng: `Chưa có nhân viên nào.` |
| Menu chính | Chọn 1–5 | Gọi chức năng tương ứng; 5 in lời chào và thoát | Sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Menu phụ | Chọn mục hợp lệ | Thực hiện mục đã chọn | Sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Tạo bảng làm việc bằng `make_staff()`, dữ liệu là bản sao để không làm thay đổi dữ liệu mẫu.
2. In menu chính, nhận lựa chọn.
3. Nếu xem bảng, kiểm tra bảng rỗng; nếu không rỗng thì nhận cách xem và in bảng gốc hoặc bản xếp hạng.
4. Nếu cập nhật, nhận thao tác và mã. Cộng doanh số kiểm tra mã trước, sau đó kiểm tra số nguyên dương; xóa thì tìm mã và xóa nhân viên.
5. Nếu tìm cao nhất / thấp nhất, gọi hàm duyệt một lượt. Nếu bảng rỗng thì in thông báo.
6. Nếu thống kê, kiểm tra bảng rỗng; sau đó đếm KPI hoặc tính trung bình.
7. Lựa chọn sai in thông báo phù hợp và quay lại menu. Chọn 5 thì in `Đã chốt bảng doanh số. Tạm biệt!` và kết thúc.

## 3. Xếp hạng: sort() hay sorted()

- `list.sort()` sắp xếp trực tiếp list đang có, trả về `None`. Vì vậy nó làm thay đổi thứ tự bảng gốc, không phù hợp với yêu cầu bảng gốc dùng cho chấm công.
- `sorted()` tạo và trả về một list mới, không thay đổi list ban đầu. Nó cần bộ nhớ phụ O(n) để lưu list kết quả.
- Chọn `sorted(staff, key=lambda person: person[2], reverse=True)`. Python sort ổn định nên nhân viên có doanh số bằng nhau vẫn giữ thứ tự tương đối ban đầu.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n): mỗi nhân viên được xét một lần | O(1): chỉ giữ hai biến tham chiếu cao nhất và thấp nhất |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) với sort so sánh thông thường | O(n) nếu tạo bản sao bằng `sorted()`; `sort()` sắp xếp tại chỗ nhưng vẫn không đáp ứng yêu cầu một lượt |

Hàm `best_and_worst()` khởi tạo cả hai kết quả bằng nhân viên đầu tiên, sau đó dùng so sánh nghiêm ngặt `>` và `<`. Vì không thay kết quả khi bằng nhau, nhân viên xuất hiện trước được giữ lại. Bảng rỗng trả về `(None, None)`.
