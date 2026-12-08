"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    # Duyệt qua toàn bộ danh sách đơn để cộng dồn tiền thu hộ (O(n))
    total_amount = 0
    for order in orders:
        total_amount += order[3]
    return len(orders), total_amount


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    # Chuẩn hóa mã cần tìm: bỏ khoảng trắng hai đầu và viết hoa
    target_code = code.strip().upper()
    comparisons = 0

    # Tìm tuyến tính từ đầu danh sách, dừng ngay khi thấy (O(n))
    for order in orders:
        comparisons += 1
        if order[0].upper() == target_code:
            return order, comparisons

    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    # Chuẩn hóa các chuỗi đầu vào trước khi kiểm tra
    clean_code = code.strip().upper()
    clean_name = name.strip()
    clean_district = district.strip()

    # Kiểm tra mã đơn không rỗng và chưa tồn tại (không phân biệt hoa thường)
    if not clean_code:
        raise ValueError("Mã đơn không được để trống")

    existing_order, _ = find_order(orders, clean_code)
    if existing_order is not None:
        raise ValueError(f"Mã đơn {clean_code} đã tồn tại")

    # Kiểm tra người nhận và quận không rỗng
    if not clean_name:
        raise ValueError("Người nhận không được để trống")

    if not clean_district:
        raise ValueError("Quận không được để trống")

    # Chuyển đổi và kiểm tra tiền thu hộ là số nguyên không âm
    try:
        cod_amount = int(str(cod_text).strip())
    except ValueError:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm") from None

    if cod_amount < 0:
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    # Dữ liệu hợp lệ: tạo đơn mới và thêm vào cuối danh sách
    new_order = [clean_code, clean_name, clean_district, cod_amount]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    # Chuẩn hóa tên quận để so sánh không phân biệt hoa thường
    target_district = district.strip().lower()
    count = 0

    # Duyệt toàn bộ danh sách để đếm các đơn thuộc quận cần tìm (O(n))
    for order in orders:
        if order[2].strip().lower() == target_district:
            count += 1

    return count
