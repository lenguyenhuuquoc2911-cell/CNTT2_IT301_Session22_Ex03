"""Chương trình menu dòng lệnh lọc sản phẩm theo giá Nguyễn Kim. Chạy: python main.py"""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. NK1007 | Nồi chiên không dầu | 2.490.000đ" và dòng tổng."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))
    print("Có %d sản phẩm" % len(rows))


def filter_menu(catalog):
    """Menu phụ lọc giá: 1 trong khoảng, 2 dưới mức giá, 3 từ mức giá trở lên, 4 quay lại."""
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")
    sub_choice = input("Chọn cách lọc (1-4): ").strip()
    if sub_choice == "1":
        # Đọc đủ hai mốc giá trước khi kiểm tra để không lệch luồng nhập.
        low_text = input("Giá từ: ")
        high_text = input("Giá đến: ")
        try:
            low_price = check_price(low_text)
            high_price = check_price(high_text)
            rows = in_range(catalog, low_price, high_price)
            show_rows(rows)
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif sub_choice == "2":
        price_text = input("Mức giá: ")
        try:
            target_price = check_price(price_text)
            rows = below(catalog, target_price)
            show_rows(rows)
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif sub_choice == "3":
        price_text = input("Mức giá: ")
        try:
            target_price = check_price(price_text)
            rows = at_least(catalog, target_price)
            show_rows(rows)
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif sub_choice == "4":
        return
    else:
        print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    codes = {product_code for _price, product_code, _name in catalog}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_rows(catalog)
        elif choice == "2":
            filter_menu(catalog)
        elif choice == "3":
            budget_text = input("Ngân sách: ")
            try:
                budget = check_price(budget_text)
                best_item, next_item = suggest(catalog, budget)
                best_text = "không có" if best_item is None else f"{best_item[1]} | {best_item[2]} | {money(best_item[0])}"
                next_text = "không có" if next_item is None else f"{next_item[1]} | {next_item[2]} | {money(next_item[0])}"
                print(f"Vừa túi tiền nhất: {best_text}")
                print(f"Rẻ nhất vượt ngân sách: {next_text}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            # Đọc đủ giá, mã, tên trước khi xử lý để không lệch luồng nhập.
            price_text = input("Giá: ")
            code_text = input("Mã sản phẩm: ")
            name_text = input("Tên sản phẩm: ")
            try:
                added_item, position = add_product(catalog, codes, price_text, code_text, name_text)
                print(f"Đã thêm {added_item[1]} ở vị trí {position + 1}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
