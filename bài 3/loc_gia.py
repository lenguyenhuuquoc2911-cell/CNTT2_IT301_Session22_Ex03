"""Lọc sản phẩm theo giá của Điện máy Nguyễn Kim: danh mục luôn xếp theo (giá, mã); mọi truy vấn dùng bisect và lát cắt."""
from bisect import bisect_left


def make_catalog():
    """Có sẵn. Dữ liệu mẫu: list (giá, mã, tên) đã xếp theo (giá, mã)."""
    return [(2490000, "NK1007", "Nồi chiên không dầu"), (3990000, "NK1002", "Máy lọc không khí"),
            (3990000, "NK1005", "Lò vi sóng"), (6490000, "NK1001", "Máy giặt 8kg"), (8990000, "NK1004", "Tủ lạnh 300L"),
            (8990000, "NK1008", "Điều hòa 1HP"), (12990000, "NK1003", "Tivi 55 inch"), (24990000, "NK1006", "Laptop văn phòng")]


def money(value):
    """Có sẵn. 3990000 -> "3.990.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_price(text):
    """Có sẵn. Giá là số nguyên từ 0 đến 200000000, cho phép dấu chấm ngăn cách (3.990.000); trả int."""
    t = text.strip().replace(".", "")
    if not t.isdigit() or int(t) > 200000000:
        raise ValueError("Giá phải là số nguyên từ 0 đến 200000000")
    return int(t)


def in_range(catalog, low, high):
    """Sản phẩm có low <= giá <= high (list MỚI theo thứ tự danh mục). low > high thì báo lỗi. Dùng bisect, không vòng lặp."""
    if low > high:
        raise ValueError(f"Khoảng giá không hợp lệ: {money(low)} - {money(high)}")
    # Mốc (low,) đứng trước mọi sản phẩm giá bằng low; (high + 1,) đứng sau mọi sản phẩm giá bằng high.
    start_index = bisect_left(catalog, (low,))
    end_index = bisect_left(catalog, (high + 1,))
    return catalog[start_index:end_index]


def below(catalog, price):
    """Sản phẩm có giá < price (list MỚI). Dùng bisect, không vòng lặp."""
    # Các phần tử trước chỉ số mốc (price,) đều có giá nhỏ hơn hẳn price.
    end_index = bisect_left(catalog, (price,))
    return catalog[:end_index]


def at_least(catalog, price):
    """Sản phẩm có giá >= price (list MỚI). Dùng bisect, không vòng lặp."""
    # Các phần tử từ chỉ số mốc (price,) trở đi đều có giá lớn hơn hoặc bằng price.
    start_index = bisect_left(catalog, (price,))
    return catalog[start_index:]


def suggest(catalog, budget):
    """Trả (sản phẩm đắt nhất có giá <= budget hoặc None, sản phẩm rẻ nhất có giá > budget hoặc None). Dùng bisect."""
    # Vị trí tách giữa nhóm giá <= budget và nhóm giá > budget.
    split_index = bisect_left(catalog, (budget + 1,))
    best_item = catalog[split_index - 1] if split_index > 0 else None
    next_item = catalog[split_index] if split_index < len(catalog) else None
    return (best_item, next_item)


def add_product(catalog, codes, price_text, code, name):
    """Thêm vào đúng chỗ theo (giá, mã); codes là tập mã đang có (cập nhật luôn). Trả (bộ đã thêm, vị trí đã chèn từ 0)."""
    price = check_price(price_text)

    normalized_code = code.strip().upper() if isinstance(code, str) else ""
    if not (len(normalized_code) == 6 and normalized_code.startswith("NK")
            and normalized_code[2:].isascii() and normalized_code[2:].isdigit()):
        raise ValueError("Mã sản phẩm phải có dạng NK và 4 chữ số")

    if normalized_code in codes:
        raise ValueError(f"Mã sản phẩm đã có: {normalized_code}")

    clean_name = name.strip() if isinstance(name, str) else ""
    if not (1 <= len(clean_name) <= 40):
        raise ValueError("Tên sản phẩm phải có từ 1 đến 40 ký tự")

    product = (price, normalized_code, clean_name)
    # Tìm vị trí chèn theo khóa (giá, mã) để nhóm cùng giá vẫn xếp tăng dần theo mã.
    position = bisect_left(catalog, (price, normalized_code))
    catalog.insert(position, product)
    codes.add(normalized_code)
    return (product, position)
