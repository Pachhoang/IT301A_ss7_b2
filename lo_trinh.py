SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def _is_valid_int(value):
    """Kiểm tra giá trị là số nguyên thực sự (không nhận bool)."""
    return type(value) is int


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    max_pos = len(route) + 1
    if not _is_valid_int(pos) or pos < 1 or pos > max_pos:
        raise ValueError(f"Vị trí phải từ 1 đến {max_pos}")

    clean_name = check_name(name)
    target_idx = pos - 1

    # Thêm một ô ở cuối rồi dịch ngược từ cuối về vị trí cần chèn để tránh ghi đè
    route.append("")
    shifted = 0
    for i in range(len(route) - 1, target_idx, -1):
        route[i] = route[i - 1]
        shifted += 1

    route[target_idx] = clean_name
    return shifted


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    n = len(route)
    if n == 0 or not _is_valid_int(pos) or pos < 1 or pos > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    target_idx = pos - 1
    removed_name = route[target_idx]

    # Dịch lần lượt các phần tử phía sau sang trái
    shifted = 0
    for i in range(target_idx, n - 1):
        route[i] = route[i + 1]
        shifted += 1

    route.pop()
    return removed_name, shifted


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    if not route or not _is_valid_int(i) or not _is_valid_int(j):
        return 0
    if i < 0:
        i = 0
    if j >= len(route):
        j = len(route) - 1

    swaps = 0
    left = i
    right = j
    while left < right:
        route[left], route[right] = route[right], route[left]
        swaps += 1
        left += 1
        right -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    if len(route) <= 1:
        return 0
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    n = len(route)
    if n == 0 or not _is_valid_int(k) or k < 1 or k > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    if k == 1 or n == 1:
        return 0

    total_swaps = 0
    total_swaps += reverse_range(route, 0, k - 2)
    total_swaps += reverse_range(route, k - 1, n - 1)
    total_swaps += reverse_range(route, 0, n - 1)
    return total_swaps