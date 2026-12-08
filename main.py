"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    raw = input(prompt).strip()
    if not raw:
        raise ValueError("Vị trí phải là số nguyên")
    sign = 1
    digits = raw
    if raw[0] in ("+", "-"):
        if raw[0] == "-":
            sign = -1
        digits = raw[1:]
    if not digits.isdigit():
        raise ValueError("Vị trí phải là số nguyên")
    return sign * int(digits)


def _print_route(route):
    """In lộ trình theo định dạng 1. A -> 2. B -> ..."""
    if not route:
        print("Lộ trình đang trống.")
        return
    parts = []
    for idx in range(len(route)):
        parts.append(f"{idx + 1}. {route[idx]}")
    print(" -> ".join(parts))


def _handle_reorder(route):
    """Xử lý chức năng 4: menu phụ sắp lại lộ trình."""
    print("1. Đảo ngược lộ trình")
    print("2. Bắt đầu từ điểm thứ k")
    sub_choice = input("Chọn kiểu sắp xếp (1-2): ").strip()

    if sub_choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược lộ trình (đổi chỗ {swaps} lần).")
    elif sub_choice == "2":
        k = read_pos("Bắt đầu từ điểm thứ: ")
        swaps = rotate_route(route, k)
        print(f"Đã xoay lộ trình bắt đầu từ điểm {k} (đổi chỗ {swaps} lần).")
    else:
        raise ValueError("Lựa chọn sắp xếp không hợp lệ")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _print_route(route)
        elif choice == "2":
            try:
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                shifted = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {shifted} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            try:
                pos = read_pos("Vị trí xóa: ")
                removed_name, shifted = remove_stop(route, pos)
                print(f"Đã xóa {removed_name} (dịch {shifted} điểm).")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            try:
                _handle_reorder(route)
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()