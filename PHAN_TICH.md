# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Phím chọn cách xem (chuỗi `"1"` hoặc `"2"`) | `1`: các nhân viên theo thứ tự trong bảng. `2`: xếp hạng doanh số giảm dần. Mỗi dòng dạng `<số thứ tự>. NV03 \| Lê Phong \| 150 triệu` | Bảng rỗng: `Chưa có nhân viên nào.` (báo ngay, không hỏi cách xem). Doanh số bằng nhau: giữ thứ tự trong bảng (NV02 trước NV04). Chọn sai: `Lựa chọn không hợp lệ.` |
| 2 (2 thao tác) | Phím chọn thao tác (chuỗi). `1`: mã nhân viên (chuỗi) + doanh số đơn mới (chuỗi, đổi sang số nguyên dương). `2`: mã nhân viên nghỉ việc (chuỗi) | `1`: `Đã cập nhật: NV05 \| Đỗ Khoa \| 85 triệu`. `2`: `Đã xóa NV03 - Lê Phong. Còn 4 nhân viên.` | Mã không có: `Lỗi: Không có nhân viên NV09` (mã được viết hoa, bỏ khoảng trắng). Doanh số là `0`, `-5`, `2.5`, `x`: `Lỗi: Doanh số phải là số nguyên dương`. Cả hai trường hợp bảng giữ nguyên. Chọn sai: `Lựa chọn không hợp lệ.` |
| 3 | Không có | Hai dòng `Cao nhất: ...` và `Thấp nhất: ...`; bằng nhau lấy người đứng trước | Bảng rỗng: `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | Phím chọn thống kê (chuỗi). `1`: ngưỡng KPI (chuỗi, đổi sang số nguyên dương). `2`: không nhập thêm | `1`: `Đạt KPI 100 triệu: 2/5 nhân viên.` (doanh số bằng ngưỡng vẫn tính là đạt). `2`: `Doanh số trung bình: 109,0 triệu.` (một chữ số thập phân, dấu phẩy) | Bảng rỗng: `Chưa có nhân viên nào.` (không chia cho 0). Ngưỡng sai: `Lỗi: Ngưỡng KPI phải là số nguyên dương`. Chọn sai: `Lựa chọn không hợp lệ.` |
| Menu chính, menu phụ | Menu chính: chuỗi, chỉ nhận `1` đến `5`. Menu phụ: chuỗi, chỉ nhận `1` hoặc `2` | Menu chính được in lại sau mỗi lượt; chọn `5` in `Đã chốt bảng doanh số. Tạm biệt!` rồi dừng | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Menu phụ sai: `Lựa chọn không hợp lệ.` Chương trình không dừng vì lỗi, chỉ hỏi lại |

## 2. Luồng chương trình

Các hàm nghiệp vụ (`doanh_so.py`) chỉ tính toán và báo lỗi bằng `ValueError`; không gọi `input()`, `print()`. Việc nhập, in và bắt lỗi nằm trong `main.py`.

```
staff = make_staff()
lặp mãi:
    in menu chính
    đọc choice
    nếu choice == "1":
        nếu staff rỗng: in "Chưa có nhân viên nào."
        ngược lại: đọc cách xem
            "1" -> in staff theo thứ tự bảng
            "2" -> in ranking(staff)        # list mới, staff không đổi
            khác -> in "Lựa chọn không hợp lệ."
    nếu choice == "2":
        đọc thao tác
            "1" -> đọc mã, đọc doanh số
                   thử add_sales(...) -> in "Đã cập nhật: ..."
                   nếu ValueError     -> in "Lỗi: <thông báo>"
            "2" -> đọc mã
                   thử remove_staff(...) -> in "Đã xóa <mã> - <tên>. Còn <n> nhân viên."
                   nếu ValueError        -> in "Lỗi: <thông báo>"
            khác -> in "Lựa chọn không hợp lệ."
    nếu choice == "3":
        (best, worst) = best_and_worst(staff)
        nếu best là None: in "Chưa có nhân viên nào."
        ngược lại: in "Cao nhất: ...", "Thấp nhất: ..."
    nếu choice == "4":
        nếu staff rỗng: in "Chưa có nhân viên nào."
        ngược lại: đọc thống kê
            "1" -> đọc ngưỡng; thử count_kpi(...) -> in "Đạt KPI <ngưỡng> triệu: <đếm>/<tổng> nhân viên."
                   nếu ValueError -> in "Lỗi: <thông báo>"
            "2" -> in trung bình, làm tròn 1 chữ số, đổi "." thành ","
            khác -> in "Lựa chọn không hợp lệ."
    nếu choice == "5": in "Đã chốt bảng doanh số. Tạm biệt!"; dừng
    khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

Ghi chú thiết kế:

- Kiểm tra bảng rỗng **trước** khi hỏi menu phụ (chức năng 1 và 4) để không bắt người dùng nhập vô ích, và để `average_sales` không bao giờ chia cho 0.
- `add_sales` kiểm tra xong mã nhân viên và số tiền rồi mới cộng, nên lỗi nào cũng không làm đổi bảng.
- Mã nhân viên được chuẩn hóa bằng `strip().upper()` ở mọi hàm tìm, cộng, xóa, nên `" nv05 "` vẫn tìm đúng `NV05`.

## 3. Xếp hạng: sort() hay sorted()

| | `list.sort()` | `sorted(list)` |
|---|---|---|
| Thứ tự bảng gốc | **Bị thay đổi** (sắp xếp tại chỗ, trả về `None`) | **Giữ nguyên**, trả về list mới |
| Bộ nhớ phụ | Không tạo list mới (Timsort vẫn có thể dùng bộ nhớ tạm) | Tạo thêm một list mới: O(n) ô tham chiếu (chỉ sao chép tham chiếu tới các list con, không sao chép dữ liệu nhân viên) |
| Thời gian | O(n log n) | O(n log n) |
| Ổn định (bằng nhau giữ thứ tự cũ) | Có | Có |

**Chọn `sorted(staff, key=lambda s: s[2], reverse=True)`.**

- Đề yêu cầu bảng gốc dùng để chấm công nên thứ tự **không được đổi** khi xem xếp hạng. `sort()` sẽ làm xáo trộn bảng gốc, vi phạm yêu cầu này. `sorted()` trả về list mới nên bảng gốc nguyên vẹn.
- Chi phí bộ nhớ phụ O(n) chỉ là n tham chiếu, chấp nhận được; còn nếu dùng `sort()` thì phải tự sao chép bảng trước (`staff[:]`), cuối cùng cũng tốn bộ nhớ tương đương mà code dài hơn.
- Thuật toán sắp xếp của Python là **ổn định**, kể cả khi có `reverse=True` (các phần tử bằng nhau vẫn giữ thứ tự ban đầu). Vì vậy NV02 (95) vẫn đứng trước NV04 (95), đúng yêu cầu bẫy 1. Không dùng `key=-doanh số` rồi tự đảo, vì `reverse=True` đã đủ gọn và đúng.

## 4. Cao nhất và thấp nhất trong một lượt

Hàm `best_and_worst` duyệt bảng đúng một lần, giữ hai biến `best` và `worst` (khởi tạo bằng phần tử đầu). Mỗi nhân viên `s`: nếu `s[2] > best[2]` thì `best = s`; nếu `s[2] < worst[2]` thì `worst = s`. Dùng so sánh **nghiêm ngặt** nên khi bằng nhau vẫn giữ người đứng trước. Bảng rỗng trả `(None, None)`.

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n): đúng một vòng lặp, tối đa 2n phép so sánh | O(1): chỉ hai biến `best`, `worst` |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) nếu dùng `sorted()`; O(1) nếu `sort()` nhưng làm đổi thứ tự bảng gốc |

Với chuỗi hàng trăm nghìn nhân viên (ví dụ n = 200.000): một lượt duyệt khoảng vài trăm nghìn phép so sánh, còn sắp xếp cỡ n log n ≈ 3,5 triệu phép so sánh. Cách sắp xếp còn phải làm thêm việc mà đề không cần (xếp toàn bộ bảng chỉ để lấy hai phần tử ở hai đầu), và nếu dùng `sort()` sẽ phá thứ tự chấm công. Vì vậy chọn **một lượt duyệt**, đồng thời tuân thủ yêu cầu không dùng `sort`, `max()`, `min()`.