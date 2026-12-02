"""Nghiệp vụ bảng doanh số tháng của nhân viên bán hàng TGDĐ Quận 7.

Mỗi nhân viên là một list: [mã nhân viên, họ tên, doanh số tháng (triệu đồng)].
"""

SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Có sẵn. Trả về bản sao bảng mẫu."""
    return [s[:] for s in SAMPLE_STAFF]


def format_staff(s):
    """Có sẵn. "NV03 | Lê Phong | 150 triệu"."""
    return f"{s[0]} | {s[1]} | {s[2]} triệu"


def parse_positive(text, message):
    """Có sẵn. Đổi chuỗi thành số nguyên dương; sai báo ValueError(message)."""
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def find_staff(staff, code):
    """Tìm nhân viên theo mã, không phân biệt hoa thường và bỏ khoảng trắng."""
    code = code.strip().upper()
    for person in staff:
        if person[0].upper() == code:
            return person
    return None


def add_sales(staff, code, amount_text):
    """Cộng doanh số đơn mới; bảng giữ nguyên nếu mã hoặc số liệu sai."""
    person = find_staff(staff, code)
    if person is None:
        raise ValueError(f"Không có nhân viên {code.strip().upper()}")
    amount = parse_positive(amount_text, "Doanh số phải là số nguyên dương")
    person[2] += amount
    return person


def remove_staff(staff, code):
    """Xóa nhân viên nghỉ việc, trả về nhân viên đã xóa."""
    person = find_staff(staff, code)
    if person is None:
        raise ValueError(f"Không có nhân viên {code.strip().upper()}")
    staff.remove(person)
    return person


def ranking(staff):
    """Trả về list mới xếp doanh số giảm dần, giữ ổn định khi bằng nhau."""
    return sorted(staff, key=lambda person: person[2], reverse=True)


def best_and_worst(staff):
    """Tìm đồng thời cao nhất và thấp nhất trong một lượt; bằng nhau lấy người trước."""
    if not staff:
        return None, None

    best = staff[0]
    worst = staff[0]
    for person in staff[1:]:
        if person[2] > best[2]:
            best = person
        if person[2] < worst[2]:
            worst = person
    return best, worst


def count_kpi(staff, threshold_text):
    """Đếm doanh số >= ngưỡng; ngưỡng sai báo ValueError."""
    threshold = parse_positive(threshold_text, "Ngưỡng KPI phải là số nguyên dương")
    count = 0
    for person in staff:
        if person[2] >= threshold:
            count += 1
    return count


def average_sales(staff):
    """Trả doanh số trung bình hoặc None khi bảng rỗng."""
    if not staff:
        return None
    total = 0
    for person in staff:
        total += person[2]
    return total / len(staff)
