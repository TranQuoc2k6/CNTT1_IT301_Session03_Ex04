"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."
INVALID_MAIN = "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
INVALID_CHILD = "Lựa chọn không hợp lệ"


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    if not rows:
        return EMPTY
    for num, s in enumerate(rows, start=1):
        print(f"{num}.{format_staff(s)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    print("1. Theo thứ tự trong bảng     2. Xếp hạng doanh số")
    pick = input("Chọn cách xem: ")
    match pick:
        case "1":
            print_rows(staff)

        case "2":
            print_rows(ranking(staff))

        case _:
            print(INVALID_CHILD)
            


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới             2. Xóa nhân viên nghỉ việc")
    pick = input("Nhập lựa chọn: ")
    match pick:
        case "1":
            code = input("Nhập mã nhân viên được cộng doanh số: ")
            amount_text = input("Nhập doanh số được cộng: ")
            s = add_sales(staff, code, amount_text)
            print(f"Cộng doanh số cho {code} thành công!")
            print(f"{format_staff(s)}")

        case "2":
            code = input("Nhập mã nhân viên cần xóa: ")
            remove_staff(staff, code)
            print(f"Đã xóa nhân viên {code} thành công!")

        case _:
            print(INVALID_CHILD)




def best_worst_menu(staff):
    """Chức năng 3: in nhân viên có doanh số cao nhất và thấp nhất."""
    best, worst = best_and_worst(staff)
    if best is None:
        print(EMPTY)
        return
    print(f"Cao nhất: {format_staff(best)}")
    print(f"Thấp nhất: {format_staff(worst)}")



def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
        # Bảng rỗng thì báo ngay, không chia cho 0 và không hỏi tiếp
    if not staff:
        print(EMPTY)
        return
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()
    if choice == "1":
        threshold_text = input("Ngưỡng KPI (triệu): ")
        try:
            count = count_kpi(staff, threshold_text)
            # Ngưỡng đã hợp lệ nên int() không lỗi; dùng để in đúng số nguyên (vd " 100 " -> 100)
            print(f"Đạt KPI {int(threshold_text.strip())} triệu: {count}/{len(staff)} nhân viên.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif choice == "2":
        average = average_sales(staff)
        # Một chữ số thập phân, đổi dấu chấm thành dấu phẩy (104.0 -> 104,0)
        average_text = f"{average:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {average_text} triệu.")
    else:
        print(INVALID_CHILD)
    


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()
    while (1):
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                view_menu(staff)
            case "2":
                update_menu(staff)
            case "3":
                best_worst_menu(staff)
            case "4":
                stats_menu(staff)
            case "5":
                print("Đã chốt bảng doanh số. Tạm biệt!")
                return
            case _:
                print(INVALID_MAIN)


if __name__ == "__main__":
    main()
