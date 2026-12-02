"""Menu CLI quản lý bảng doanh số tháng TGDĐ Quận 7."""

from doanh_so import (
    make_staff, format_staff, add_sales, remove_staff, ranking,
    best_and_worst, count_kpi, average_sales,
)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In danh sách nhân viên có số thứ tự."""
    for index, person in enumerate(rows, 1):
        print(f"{index}. {format_staff(person)}")


def view_menu(staff):
    """Menu xem bảng theo thứ tự gốc hoặc xếp hạng."""
    if not staff:
        print(EMPTY)
        return
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    rows = staff if choice == "1" else ranking(staff)
    print_rows(rows)


def update_menu(staff):
    """Menu cộng doanh số hoặc xóa nhân viên."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = input("Chọn cập nhật: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Mã nhân viên: ")
    try:
        if choice == "1":
            amount = input("Doanh số đơn mới (triệu): ")
            person = add_sales(staff, code, amount)
            print(f"Đã cập nhật: {format_staff(person)}")
        else:
            person = remove_staff(staff, code)
            print(f"Đã xóa {person[0]} - {person[1]}. Còn {len(staff)} nhân viên.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def stats_menu(staff):
    """Menu đếm KPI hoặc tính doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    if choice == "1":
        threshold_text = input("Ngưỡng KPI (triệu): ")
        try:
            threshold = int(threshold_text.strip()) if threshold_text.strip().isdigit() else 0
            count = count_kpi(staff, threshold_text)
            print(f"Đạt KPI {threshold} triệu: {count}/{len(staff)} nhân viên.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        average = average_sales(staff)
        print(f"Doanh số trung bình: {average:.1f}".replace(".", ",") + " triệu.")


def main():
    """Lặp menu chính cho đến khi người dùng chọn thoát."""
    staff = make_staff()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(staff)
        elif choice == "2":
            update_menu(staff)
        elif choice == "3":
            if not staff:
                print(EMPTY)
            else:
                best, worst = best_and_worst(staff)
                print(f"Cao nhất: {format_staff(best)}")
                print(f"Thấp nhất: {format_staff(worst)}")
        elif choice == "4":
            stats_menu(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
