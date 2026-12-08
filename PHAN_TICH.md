# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không|Danh sách từng đơn in ra theo định dạng  |Không có bẫy, nếu 0 có đơn in ra 0 đơn thôi |
| 2 |Mã đơn(str)(trip)(upper). Người nhận(str)(strip). Quận(str)(strip). Tiền thu hộ (int >=0) |Thêm đơn mới vào cuối danh sách |Mã trống khoảng chứa khoảng trắng. Mã đã tồn tại(Không phân biệt hoa hay thường) Người nhận trống. Quận trống. Tiền thu hộ phải có số nguyên không âm  |
| 3 |Mã đơn cần tìm(str)(strip)(upper) |Nếu tìm thấy thì in ra đơn đấy với đầy đủ thông tin |Không tìm thấy mã, hoặc danh sách rỗng. Lưu ý nếu nhập dư khoảng trắng hoặc lẫn lộn chữ hoa hay thường thì vẫn sẽ tự động chuẩn hóa thành viết hoa hết và loại bỏ khoảng trắng dư thừa và tìm kiếm bình thường |
| 4 |Tên quận(str)(strip), so sánh không phân biệt hoa/thường |Quận (tên) có (k) mã đơn |Nếu quận mà không có đơn nào hoặc khập không khớp quận nào trong danh sách: in quận(tên) có 0 đơn  |
| Menu |Lựa chọn chức năng(str) nhập từ bàn phím, số nguyên từ 1 đến 5 |Điều hướng vào chức năng tương ứng (1-4). Riêng chức năng 5, thoát chương trình thì thêm cái in ra: Đã lưu ca làm việc. Tạm biệt |Nhập ngoài khoảng 1-5 hoặc sai định dạng là abc hãy khoảng rỗng các kiểu thì in ra thông báo lỗi không hợp lệ. Vui lòng nhập số từ 1 đến 5. Sau đó hiển thị lại nemu để người dùng đọc menu tiếp và chọn chức năng |

## 2. Luồng chương trình
Khởi tạo dữ liệu|
Vòng lặp chính|
Kiểm tra lựa chọn menu| 
Xử lý từng chức năng|

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu |1 lần(Ví dụ mã nằm ở vị trí đầu tiên) |1 lần trong trường hợp tốt nhất  | 
| Mã ở cuối |5 lần(Trường hợp xấu nhất) |n lần |
| Mã không có |5 lần (Phải đi duyệt qua hết 5 đơn rồi mới in ra được không có) |n lần  |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
|1 |O(n) |Duyệt qua toàn bộ n đơn hàng 1 lần  |
|2 |O(n) |Duyệt qua n đơn hiện có để kiểm tra mã trùng đơn trước khi thêm. Thao tác thêm append() vào cuối list thì chỉ tốn 1 bước nữa là O(1) |
|3 |O(n) |Tìm kiếm đơn hàng thì duyệt qua tất cả các đơn 1 lần thôi |
|4 |O(n) |Bắt buộc phải duyệt qua tất cả n đơn hàng trong danh sách để kiểm tra và đếm tất cả các đơn thuộc quận cần tìm |
