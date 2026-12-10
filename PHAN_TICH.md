# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem k thông báo mới nhất | k (chuỗi số); k <= 0 hoặc không phải số nguyên là sai | Danh sách k phần tử đầu; k lớn hơn size thì lấy hết | K trả `ValueError("Số thông báo phải là số nguyên dương")`; bảng rỗng trả `[]` |
| Thêm thông báo | Chuỗi nội dung | Đưa thông báo hợp lệ lên đầu và in số lượng | Sau `strip()`, độ dài không thuộc [1, 60] báo `ValueError("Thông báo phải có từ 1 đến 60 ký tự")` |
| Xem thông báo thứ i | i (chuỗi số), đếm từ 1 | In phần tử head nếu i = 1 | Ngoài 1..size báo `ValueError("Thứ tự phải từ 1 đến <size>")` |
| Đo so sánh | Chọn loại đo và bộ kích thước có sẵn | In bảng n và thời gian list/linked list | Lựa chọn sai: `Lựa chọn không hợp lệ.` |
| Thoát | Chọn 5 | In lời cảm ơn và kết thúc | Lựa chọn chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo bảng mẫu bằng `make_feed()`.
2. In menu chính và đọc lựa chọn.
3. Chọn 1: nhập k, gọi `latest()`, in từng phần tử kèm số thứ tự.
4. Chọn 2: nhập nội dung, gọi `push()`, in số lượng sau khi thêm.
5. Chọn 3: nhập i, gọi `notice_at()`, in thông báo thứ i.
6. Chọn 4: chọn phép đo, dựng dữ liệu ngoài thời gian đo và gọi hai hàm benchmark.
7. Chọn 5: in lời cảm ơn và thoát.
8. Mọi dữ liệu sai đều bắt `ValueError` tại menu và in lại `Lỗi: <nội dung>`, không thoát chương trình.

## 3. Big-O

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu | O(n) hoặc O(n) trung bình theo n phần tử lần lượt | O(1) cho mỗi lần; O(n) khi thêm n phần tử | List phải dịch n phần tử khi `insert(0, ...)`; linked list chỉ đổi head |
| Đọc vị trí i | O(1) | O(i), trường hợp xấu O(n) | List truy cập trực tiếp; linked list phải đi qua i node |

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo: Python 3.12 trên máy hiện tại. Chạy lại bằng `bench_front()` và `bench_index()` để lấy số mới nhất.

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---|---|---|
| Thêm vào đầu | 10000 | 44.95 | 3.66 |
| Thêm vào đầu | 20000 | 119.54 | 6.64 |
| Thêm vào đầu | 40000 | 468.71 | 13.81 |
| Đọc theo vị trí | 2000 | 0.0055 | 4.76 |
| Đọc theo vị trí | 4000 | 0.0057 | 10.50 |
| Đọc theo vị trí | 8000 | 0.0053 | 22.15 |

Khi n tăng gấp đôi:

| Phép đo | Khoảng n | Tăng của list | Tăng của danh sách liên kết |
|---|---|---|---|
| Thêm vào đầu | 10000 -> 20000 | khoảng 2.66 lần | khoảng 1.81 lần |
| Thêm vào đầu | 20000 -> 40000 | khoảng 3.92 lần | khoảng 2.08 lần |
| Đọc theo vị trí | 2000 -> 4000 | dao động do phép đo rất nhỏ | khoảng 2.21 lần |
| Đọc theo vị trí | 4000 -> 8000 | dao động do phép đo rất nhỏ | khoảng 2.11 lần |

## 5. Kết luận

- Thêm thông báo mới nên dùng danh sách liên kết đơn: thao tác `add_first()` là O(1) và không dịch phần tử.
- Xem k thông báo mới nhất liên tục từ head cũng phù hợp với danh sách liên kết; duyệt k phần tử là O(k).
- Xem thông báo thứ i chỉ nên dùng list nếu truy cập ngẫu nhiên diễn ra rất thường xuyên; danh sách liên kết có chi phí O(i).
- Tiki cần kết hợp theo luồng sản phẩm: linked list cho luồng thêm/thấy thông báo mới, nhưng có thể dùng cấu trúc hỗ trợ truy cập theo chỉ số nếu chức năng thứ i là mục tiêu chính.
