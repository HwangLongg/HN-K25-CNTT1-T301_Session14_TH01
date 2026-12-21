# Phân tích và thiết kế: thẻ thành viên WinMart

## 1. Input / Output

Dữ liệu được lưu trong dict, khóa là số điện thoại đã chuẩn hóa, giá trị là điểm (số nguyên không âm). Ban đầu có 4 thành viên.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Tra điểm | Số điện thoại (chuỗi) | Thành viên 0912345678: 120 điểm | Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; Lỗi: Không có thành viên 0999999999 |
| 2. Đăng ký | Số điện thoại (chuỗi) | Đã đăng ký 0977888999, điểm: 0 | Lỗi: Số điện thoại đã là thành viên; lỗi số điện thoại sai dạng |
| 3. Tích điểm | Số điện thoại và số tiền hóa đơn (chuỗi nhập từ bàn phím, sau đó đổi thành số nguyên) | Cộng 125 điểm. Tổng: 125 điểm (ví dụ hóa đơn 125900 đồng, trước đó có 0 điểm) | Lỗi: Số tiền phải là số nguyên từ 1000 trở lên; lỗi số điện thoại sai hoặc không có thành viên |
| 4. Đổi điểm | Số điện thoại và số điểm muốn đổi (chuỗi, sau đó đổi thành số nguyên) | Đổi điểm thành công. Còn lại: 25 điểm (125 đổi 100) | Lỗi: Số điểm đổi phải là số nguyên dương; Lỗi: Không đủ điểm (hiện có 125); lỗi số điện thoại sai hoặc không có thành viên |
| 5. Hủy thẻ | Số điện thoại (chuỗi) | Đã hủy thẻ 0901112223 (0 điểm bị hủy) | Lỗi: Không có thành viên 0901112223; lỗi số điện thoại sai dạng |
| 6. Thoát | Lựa chọn 6 | Đang có 4 thành viên. Tạm biệt! (số thành viên tùy dữ liệu hiện tại) | Không có |

### Các trường hợp biên

- Số 0912 345 678, 0912.345.678 và 0912345678 đều trở thành 0912345678. Đăng ký lại một trong các dạng này sẽ báo trùng.
- Số 9 hoặc 11 chữ số, không bắt đầu bằng 0, chứa chữ cái hoặc chuỗi rỗng đều báo "Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0".
- Số tiền 999, -1000, 12.5, abc, chuỗi rỗng đều báo "Lỗi: Số tiền phải là số nguyên từ 1000 trở lên".
- Đổi điểm 0, -1, 1.5 hoặc chữ báo "Lỗi: Số điểm đổi phải là số nguyên dương". Đổi nhiều hơn điểm hiện có báo "Lỗi: Không đủ điểm (hiện có <điểm>)". Không thay đổi dữ liệu khi thao tác thất bại.
- Thẻ có 0 điểm vẫn tồn tại, tra được và hủy được. Sau khi hủy, tra, tích, đổi hoặc hủy lần nữa đều báo "Lỗi: Không có thành viên <số>".
- Menu sai báo "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6." rồi in lại menu.
- Với 200.000 thành viên, hàm tra dùng trực tiếp khóa dict, không duyệt danh sách. Bộ kiểm tra gốc thử 100.000 lần tra trong giới hạn 2 giây.

## 2. Luồng chương trình

1. Tạo dict mẫu bằng make_members().
2. In menu và đọc lựa chọn.
3. Nếu chọn 6: in số thành viên bằng len(members) rồi thoát.
4. Nếu chọn sai: báo lỗi, quay lại menu.
5. Đọc số điện thoại và dữ liệu cần thiết theo chức năng.
6. Chuẩn hóa và kiểm tra số điện thoại. Sau đó:
   - Tra: kiểm tra khóa có trong dict và trả điểm.
   - Đăng ký: kiểm tra khóa chưa có, gán giá trị 0.
   - Tích: kiểm tra thành viên và số tiền; điểm cộng = amount // 1000.
   - Đổi: kiểm tra thành viên, số điểm dương và không vượt số đang có; trừ điểm.
   - Hủy: lấy điểm hiện tại, xóa khóa bằng del.
7. Nếu hàm nghiệp vụ báo ValueError thì main bắt lỗi và in "Lỗi: ..." thay vì dừng chương trình.
8. Quay lại bước 2.

Hàm nghiệp vụ chỉ nhận tham số và trả kết quả hoặc báo lỗi. Việc nhập và in kết quả nằm trong main.py.

## 3. Dict hay list

Gọi n là số thành viên. Số điện thoại có độ dài cố định 10 chữ số.

- List: muốn tìm theo số điện thoại phải duyệt từng phần tử. Trung bình và xấu nhất mất O(n).
- Dict: dùng bảng băm để tìm vị trí theo khóa, tra cứu trung bình O(1). Trường hợp xấu nhất do va chạm băm nhiều có thể O(n), nhưng không phải trường hợp thông thường.

Với n = 200.000 và 100.000 lần tra:

| Cách lưu | So sánh mỗi lần tra (ước lượng) | Tổng |
|---|---|---|
| List (tìm thấy, vị trí ngẫu nhiên) | (200.000 + 1) / 2 ≈ 100.000 | Khoảng 10 tỷ |
| List (xấu nhất hoặc không có) | 200.000 | 20 tỷ |
| Dict (trung bình) | Số phép so sánh nhỏ, O(1) | Cỡ 100.000 lượt tra khóa, có thể nhiều hơn một số phép so sánh do va chạm và do kiểm tra tồn tại |

Số phép so sánh của dict chỉ là ước lượng theo độ phức tạp, không phải số đo chính xác. Vì dict không cần duyệt tất cả thành viên nên thích hợp với siêu thị đông khách.

## 4. Chuẩn hóa số điện thoại

Dict phân biệt các chuỗi khác nhau. Nếu bỏ chuẩn hóa, "0912 345 678" và "0912345678" là hai khóa khác nhau, dễ tạo thẻ trùng hoặc báo không tìm thấy dù thẻ đã tồn tại.

normalize_phone() bỏ khoảng trắng và dấu chấm về cùng một chuỗi. Sau đó check_phone() kiểm tra đúng 10 chữ số, bắt đầu bằng 0. Giữ số điện thoại ở dạng chuỗi để không mất số 0 đầu.

Cần thực hiện chuẩn hóa trước mọi thao tác: tra, đăng ký, tích, đổi và hủy thẻ.
