"""Chương trình menu dòng lệnh thẻ thành viên WinMart. Chạy: python main.py"""
from the_thanh_vien import make_members, find_member, register, add_points, redeem, cancel, normalize_phone


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== WINMART - THẺ THÀNH VIÊN =====")
    print("1. Tra điểm")
    print("2. Đăng ký thành viên")
    print("3. Tích điểm theo hóa đơn")
    print("4. Đổi điểm")
    print("5. Hủy thẻ")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    members = make_members()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
            if choice == "6":
                print(f"Đang có {len(members)} thành viên. Tạm biệt!")
                break
            if choice not in ("1", "2", "3", "4", "5"):
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
                continue

            text = input("Số điện thoại: ")
            phone = normalize_phone(text)
            if choice == "1":
                points = find_member(members, text)
                print(f"Thành viên {phone}: {points} điểm")
            elif choice == "2":
                phone = register(members, text)
                print(f"Đã đăng ký {phone}, điểm: 0")
            elif choice == "3":
                amount_text = input("Số tiền hóa đơn: ")
                added, total = add_points(members, text, amount_text)
                print(f"Cộng {added} điểm. Tổng: {total} điểm")
            elif choice == "4":
                points_text = input("Số điểm đổi: ")
                remaining = redeem(members, text, points_text)
                print(f"Đổi điểm thành công. Còn lại: {remaining} điểm")
            elif choice == "5":
                points = cancel(members, text)
                print(f"Đã hủy thẻ {phone} ({points} điểm bị hủy)")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            print(f"Đang có {len(members)} thành viên. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
