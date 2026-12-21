"""Thẻ thành viên WinMart: tra, đăng ký, tích điểm, đổi điểm, hủy thẻ theo số điện thoại."""


def normalize_phone(text):
    """Có sẵn. Bỏ khoảng trắng và dấu chấm trong số điện thoại."""
    return text.replace(" ", "").replace(".", "")


def make_members():
    """Có sẵn. Dữ liệu mẫu: số điện thoại -> điểm."""
    return {"0912345678": 120, "0987654321": 35, "0901112223": 0, "0933444555": 480}


def check_phone(phone):
    """Số đã chuẩn hóa: 10 chữ số, bắt đầu bằng 0; sai thì ValueError."""
    if len(phone) != 10 or not phone.startswith("0") or not phone.isascii() or not phone.isdigit():
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")


def find_member(members, text):
    """Điểm của thành viên; không có thì ValueError("Không có thành viên <số>")."""
    phone = normalize_phone(text)
    check_phone(phone)
    if phone not in members:
        raise ValueError("Không có thành viên " + phone)
    return members[phone]


def register(members, text):
    """Đăng ký thành viên mới với 0 điểm; trả số đã chuẩn hóa."""
    phone = normalize_phone(text)
    check_phone(phone)
    if phone in members:
        raise ValueError("Số điện thoại đã là thành viên")
    members[phone] = 0
    return phone


def add_points(members, text, amount_text):
    """Tích điểm: mỗi 1.000 đồng hóa đơn được 1 điểm; trả (điểm cộng, tổng điểm)."""
    phone = normalize_phone(text)
    old_points = find_member(members, phone)
    # Kiểm tra số tiền trước khi thay đổi điểm.
    try:
        amount = int(amount_text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")
    if amount < 1000 or not amount_text.strip().lstrip("+").isdecimal():
        raise ValueError("Số tiền phải là số nguyên từ 1000 trở lên")
    added = amount // 1000
    members[phone] = old_points + added
    return added, members[phone]


def redeem(members, text, points_text):
    """Đổi điểm; trả số điểm còn lại."""
    phone = normalize_phone(text)
    old_points = find_member(members, phone)
    try:
        points = int(points_text)
    except ValueError:
        raise ValueError("Số điểm đổi phải là số nguyên dương")
    if points <= 0 or not points_text.strip().lstrip("+").isdecimal():
        raise ValueError("Số điểm đổi phải là số nguyên dương")
    if points > old_points:
        raise ValueError(f"Không đủ điểm (hiện có {old_points})")
    members[phone] = old_points - points
    return members[phone]


def cancel(members, text):
    """Hủy thẻ; trả số điểm bị hủy theo thẻ."""
    phone = normalize_phone(text)
    old_points = find_member(members, phone)
    del members[phone]
    return old_points
