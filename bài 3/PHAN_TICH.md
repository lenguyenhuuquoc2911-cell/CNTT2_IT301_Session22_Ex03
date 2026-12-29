# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

Kho nộp bài: `[Tên Lớp]_IT301_Session20_TH03`

## 1. Input / Output

Quy ước chung: `catalog` là `list[tuple[int, str, str]]` gồm các bộ `(giá, mã, tên)` **luôn được xếp tăng dần theo `(giá, mã)`**; `codes` là `set[str]` lưu toàn bộ mã viết hoa hiện có để kiểm tra trùng nhanh. Giá nhập là chuỗi số nguyên từ `0` đến `200.000.000` (cho phép dấu chấm ngăn cách hàng nghìn như `3.990.000`, kiểm tra qua hàm có sẵn `check_price`). Mã hợp lệ sau chuẩn hóa viết hoa có dạng `NK` kèm `4` chữ số ASCII; tên hợp lệ sau `strip()` có độ dài từ `1` đến `40` ký tự. Mọi hàm lọc và gợi ý trong `loc_gia.py` chỉ dùng `bisect_left` và lát cắt (không vòng lặp, không gọi `input()`/`print()`, không sửa `catalog`).

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem danh mục** | Lựa chọn `"1"` (`str`); dùng `catalog` hiện tại | In từng dòng `<stt>. <mã> | <tên> | <giá có chấm>đ` (từ `1`) và kết thúc bằng `Có <n> sản phẩm` (mẫu: 8 sản phẩm từ `NK1007` đến `NK1006`) | Danh mục rỗng → chỉ in `Có 0 sản phẩm` |
| **2. Lọc theo giá** *(menu phụ)* | Lựa chọn `"2"` (`str`), sau đó chọn cách lọc `"1"`–`"4"` (`str`):<br>• `1`: `low_text`, `high_text` (`str`)<br>• `2`: `price_text` (`str`, `< price`)<br>• `3`: `price_text` (`str`, `>= price`)<br>• `4`: quay lại menu chính | Trả **list mới** theo thứ tự danh mục và in qua `show_rows(rows)` kết thúc bằng `Có <k> sản phẩm`.<br>• **Bẫy 1 (đúng bằng hai đầu):** `3.990.000` đến `8.990.000` → đủ `5` sản phẩm (`NK1002`, `NK1005`, `NK1001`, `NK1004`, `NK1008`) | • **Bẫy 2 (khoảng ngược):** `9000000` đến `3000000` → `Lỗi: Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ`<br>• **Bẫy 2 (khoảng rỗng):** `4.000.000` đến `6.000.000`, `below(0)`, `at_least(30.000.000)` hoặc danh mục rỗng → `Có 0 sản phẩm`<br>• **Giá sai định dạng/miền:** `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`<br>• **Chọn lọc ngoài 1–4** (`"7"`): `Lỗi: Lựa chọn lọc phải từ 1 đến 4`<br>• **Bẫy 5 (100.000 SP):** truy vấn hoàn tất trong `~1,01 s` (< 2 s), không dùng `for`/`while` |
| **3. Gợi ý theo ngân sách** | Lựa chọn `"3"` (`str`), `budget_text` (`str`) | In hai dòng:<br>`Vừa túi tiền nhất: <mã> | <tên> | <giá>` *(đắt nhất `<= budget`)*<br>`Rẻ nhất vượt ngân sách: <mã> | <tên> | <giá>` *(rẻ nhất `> budget`)*<br>Ví dụ `8990000` → `NK1008` và `NK1003` | • **Bẫy 3 (nhỏ hơn mọi giá, ví dụ `2000000`):** `Vừa túi tiền nhất: không có`; dòng sau là `NK1007`<br>• **Bẫy 3 (lớn hơn hoặc bằng mọi giá, ví dụ `30000000`):** dòng đầu là `NK1006`; `Rẻ nhất vượt ngân sách: không có`<br>• **Bẫy 3 (danh mục rỗng):** cả hai dòng đều `không có`<br>• **Giá sai (`-5`):** `Lỗi: Giá phải là số nguyên từ 0 đến 200000000` |
| **4. Thêm sản phẩm** | Lựa chọn `"4"` (`str`), `price_text`, `code_text`, `name_text` (`str`) | Chèn vào đúng vị trí theo `(giá, mã)`, cập nhật `codes`; in `Đã thêm <MÃ> ở vị trí <i>` (đếm từ `1`).<br>• **Bẫy 4 (cùng giá):** `nk1009` giá `3.990.000` chèn sau `NK1002`, `NK1005` (chỉ số `3`, in vị trí `4`) | • **Giá sai:** `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`<br>• **Mã sai (`NK10`):** `Lỗi: Mã sản phẩm phải có dạng NK và 4 chữ số`<br>• **Mã trùng (`nk1001`):** `Lỗi: Mã sản phẩm đã có: NK1001`<br>• **Tên sai (`""`, `> 40` ký tự):** `Lỗi: Tên sản phẩm phải có từ 1 đến 40 ký tự`<br>*(Mọi lỗi đều không làm thay đổi `catalog` hay `codes`)* |
| **5. Thoát** | Lựa chọn `"5"` (`str`) | In `Danh mục có <n> sản phẩm. Tạm biệt!` và thoát vòng lặp | — |
| **Lựa chọn menu chính ngoài 1–5** | Chuỗi khác (`"9"`, `""`, ...) | — | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu |

## 2. Luồng chương trình và menu phụ

**Thiết kế tổng thể (`main.py`):**

- `main()` khởi tạo `catalog = make_catalog()` (`8` sản phẩm mẫu) và tập `codes = {code for _, code, _ in catalog}`.
- Mỗi lượt vòng lặp `while True`, chương trình gọi `show_menu()` rồi đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
- Khi chọn `"2"`, chương trình chuyển sang hàm `filter_menu(catalog)`. **Menu phụ xử lý đúng một lượt lọc** (hoặc báo lỗi / quay lại nếu chọn `"4"`), sau đó kết thúc hàm và trả điều khiển về vòng lặp menu chính — đúng với kịch bản màn hình mẫu và luồng phím kiểm thử.
- Mọi thao tác đọc dữ liệu có nhiều trường (khoảng giá `1`, thêm sản phẩm `4`) đều đọc đủ các dòng `input()` trước khi gọi hàm kiểm tra trong khối `try ... except ValueError` để không bị lệch luồng nhập khi có lỗi.

**Mã giả:**

```text
hàm filter_menu(catalog):
    in menu phụ: 1. Trong khoảng giá | 2. Dưới mức giá | 3. Từ mức giá trở lên | 4. Quay lại
    sub_choice <- trim(input("Chọn cách lọc (1-4): "))
    nếu sub_choice == "1":
        low_text <- input("Giá từ: ")
        high_text <- input("Giá đến: ")
        thử:
            low_price <- check_price(low_text)
            high_price <- check_price(high_text)
            show_rows(in_range(catalog, low_price, high_price))
        bắt ValueError as err: in "Lỗi: " + err
    ngược lại nếu sub_choice == "2":
        price_text <- input("Mức giá: ")
        thử: show_rows(below(catalog, check_price(price_text)))
        bắt ValueError as err: in "Lỗi: " + err
    ngược lại nếu sub_choice == "3":
        price_text <- input("Mức giá: ")
        thử: show_rows(at_least(catalog, check_price(price_text)))
        bắt ValueError as err: in "Lỗi: " + err
    ngược lại nếu sub_choice == "4":
        quay lại
    ngược lại:
        in "Lỗi: Lựa chọn lọc phải từ 1 đến 4"

hàm main():
    catalog <- make_catalog()
    codes <- tập hợp mã sản phẩm từ catalog
    lặp mãi mãi:
        show_menu()
        choice <- trim(input("Chọn chức năng (1-5): "))
        nếu choice == "1": show_rows(catalog)
        ngược lại nếu choice == "2": filter_menu(catalog)
        ngược lại nếu choice == "3":
            budget_text <- input("Ngân sách: ")
            thử:
                (best_item, next_item) <- suggest(catalog, check_price(budget_text))
                in "Vừa túi tiền nhất: " + định_dạng_hoặc_không_có(best_item)
                in "Rẻ nhất vượt ngân sách: " + định_dạng_hoặc_không_có(next_item)
            bắt ValueError as err: in "Lỗi: " + err
        ngược lại nếu choice == "4":
            price_text <- input("Giá: ")
            code_text <- input("Mã sản phẩm: ")
            name_text <- input("Tên sản phẩm: ")
            thử:
                (added_item, pos) <- add_product(catalog, codes, price_text, code_text, name_text)
                in "Đã thêm " + added_item[1] + " ở vị trí " + (pos + 1)
            bắt ValueError as err: in "Lỗi: " + err
        ngược lại nếu choice == "5":
            in "Danh mục có " + len(catalog) + " sản phẩm. Tạm biệt!"
            dừng vòng lặp
        ngược lại:
            in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

### 3.1. Mốc tìm cho `bisect_left` ở từng hàm nghiệp vụ

| Hàm | Điều kiện cần lấy | Mốc tìm truyền vào `bisect_left` | Công thức trả về |
|---|---|---|---|
| **`in_range(catalog, low, high)`** | `low <= giá <= high` | `start = bisect_left(catalog, (low,))`<br>`end = bisect_left(catalog, (high + 1,))` | `catalog[start:end]` |
| **`below(catalog, price)`** | `giá < price` | `end = bisect_left(catalog, (price,))` | `catalog[:end]` |
| **`at_least(catalog, price)`** | `giá >= price` | `start = bisect_left(catalog, (price,))` | `catalog[start:]` |
| **`suggest(catalog, budget)`** | Đắt nhất `<= budget` và rẻ nhất `> budget` | `split = bisect_left(catalog, (budget + 1,))` | `(catalog[split - 1] nếu split > 0 else None,`<br>` catalog[split] nếu split < len(catalog) else None)` |
| **`add_product(...)`** | Chèn đúng thứ tự `(giá, mã)` | `pos = bisect_left(catalog, (price, normalized_code))` | `catalog.insert(pos, product)` |

### 3.2. Vì sao bộ 1 phần tử `(giá,)` đứng trước mọi sản phẩm cùng giá

Trong Python, hai tuple được so sánh theo **thứ tự từ điển**:
1. So từng phần tử từ trái sang phải (ở đây là phần tử đầu tiên — `giá`).
   - Nếu sản phẩm có `giá_sp < p`: `(giá_sp, mã_sp, tên_sp) < (p,)` là `True`.
   - Nếu sản phẩm có `giá_sp > p`: `(giá_sp, mã_sp, tên_sp) < (p,)` là `False`.
2. Khi mọi phần tử chung đều bằng nhau (`giá_sp == p`), Python so **độ dài của tuple**: tuple ngắn hơn được xem là nhỏ hơn. Vì `len((p,)) == 1 < 3 == len((p, mã, tên))`, nên luôn có:

```python
(3990000,) < (3990000, "NK1002", "Máy lọc không khí")  # True
```

Hệ quả: khi gọi `bisect_left(catalog, (p,))`, vị trí chèn trả về luôn nằm **ngay trước sản phẩm đầu tiên có giá `>= p`** (bằng đúng số lượng sản phẩm có giá nhỏ hơn hẳn `p`).

### 3.3. Bảng vị trí trên dữ liệu mẫu `make_catalog()`

Dữ liệu mẫu (`8` sản phẩm, chỉ số `0..7`):

| Chỉ số | `0` | `1` | `2` | `3` | `4` | `5` | `6` | `7` |
|---|---|---|---|---|---|---|---|---|
| Giá | `2.490.000` | `3.990.000` | `3.990.000` | `6.490.000` | `8.990.000` | `8.990.000` | `12.990.000` | `24.990.000` |
| Mã | `NK1007` | `NK1002` | `NK1005` | `NK1001` | `NK1004` | `NK1008` | `NK1003` | `NK1006` |

Vị trí trả về của bốn mốc đề yêu cầu:

| Mốc giá `p` | `bisect_left(c, (p,))` | `bisect_right(c, (p,))` | `bisect_left(c, (p + 1,))` | Ý nghĩa tại chỉ số `bisect_left(c, (p,))` |
|---|---|---|---|---|
| **`3.990.000`** | **`1`** | `1` | `3` | Đứng ngay trước `NK1002` (`3.990.000`); có `1` SP rẻ hơn (`NK1007`) |
| **`4.000.000`** | **`3`** | `3` | `3` | Đứng ngay trước `NK1001` (`6.490.000`), sau cả 2 SP `3.990.000` |
| **`8.990.000`** | **`4`** | `4` | `6` | Đứng ngay trước `NK1004` (`8.990.000`) — chưa đi qua nhóm `8.990.000` |
| **`9.000.000`** | **`6`** | `6` | `6` | Đứng ngay trước `NK1003` (`12.990.000`), sau cả 2 SP `8.990.000` |

## 4. Mốc "giá đến + 1"

### 4.1. Vì sao đầu trên dùng `bisect_left(catalog, (high + 1,))`

Giá sản phẩm đều là **số nguyên**. Do đó với mọi sản phẩm có giá `g`:

```text
g <= high   <=>   g < high + 1
g >  high   <=>   g >= high + 1
```

Mốc `(high + 1,)` luôn lớn hơn mọi bộ 3 phần tử `(high, mã, tên)` (vì phần tử đầu `high + 1 > high`), nhưng vẫn nhỏ hơn mọi bộ có giá từ `high + 1` trở lên. Vì vậy `bisect_left(catalog, (high + 1,))` luôn trỏ chính xác tới **ngay sau toàn bộ nhóm sản phẩm có giá bằng `high`**:

- Với khoảng `3.990.000` đến `8.990.000`:
  - `start = bisect_left(c, (3990000,)) = 1`
  - `end = bisect_left(c, (8990001,)) = 6`
  - `c[1:6]` gồm đúng **5** sản phẩm: `['NK1002', 'NK1005', 'NK1001', 'NK1004', 'NK1008']`.
- Với `suggest(c, 8990000)`:
  - `split = bisect_left(c, (8990001,)) = 6`
  - `c[5]` là `NK1008` (đắt nhất `<= 8.990.000`), `c[6]` là `NK1003` (rẻ nhất `> 8.990.000`).

### 4.2. Vì sao `bisect_right(catalog, (high,))` bị sai

Trong danh mục, không có phần tử nào thực sự **bằng** tuple 1 phần tử `(high,)`, vì mọi phần tử đều là tuple 3 phần tử `(giá, mã, tên)`. Với nhóm sản phẩm giá bằng `high`, ta luôn có `(high,) < (high, mã, tên)`, tức là **phần tử bằng `high` đều được xếp là lớn hơn hẳn mốc `(high,)`**.

Do đó `bisect_right(catalog, (high,))` **không thể vượt qua** các sản phẩm giá bằng `high` — nó trả về **y hệt `bisect_left(catalog, (high,))`**. Ví dụ thực tế trên `make_catalog()`:
- `bisect_right(c, (8990000,))` trả **`4`** (chứ không phải `6`).
- Nếu lấy lát cắt `c[bisect_left(c, (3990000,)) : bisect_right(c, (8990000,))]`, ta chỉ nhận `c[1:4] = ['NK1002', 'NK1005', 'NK1001']` — **mất sạch cả hai sản phẩm đúng giá `8.990.000`** (`NK1004` và `NK1008`).

## 5. Big-O

Gọi **`n = len(catalog)`** là tổng số sản phẩm trong danh mục và **`k`** là số sản phẩm khớp điều kiện lọc (`0 <= k <= n`).

| Hàm / Thao tác | Tìm kiếm / Kiểm tra | Tạo kết quả / Cập nhật | Độ phức tạp thời gian tổng | Bộ nhớ phụ |
|---|---|---|---|---|
| **`check_price(text)`** | `O(L)` với `L` là độ dài chuỗi giá (rất nhỏ, coi như `O(1)`) | — | **`O(1)`** | **`O(1)`** |
| **`in_range(catalog, low, high)`** | 2 lần `bisect_left`: **`O(log n)`** | Lát cắt `catalog[start:end]`: **`O(k)`** | **`O(log n + k)`** | **`O(k)`** |
| **`below(catalog, price)`** | 1 lần `bisect_left`: **`O(log n)`** | Lát cắt `catalog[:end]`: **`O(k)`** | **`O(log n + k)`** | **`O(k)`** |
| **`at_least(catalog, price)`** | 1 lần `bisect_left`: **`O(log n)`** | Lát cắt `catalog[start:]`: **`O(k)`** | **`O(log n + k)`** | **`O(k)`** |
| **`suggest(catalog, budget)`** | 1 lần `bisect_left`: **`O(log n)`** | Truy cập 2 phần tử kề nhau: **`O(1)`** | **`O(log n)`** | **`O(1)`** |
| **`add_product(...)`** | `check_price` `O(1)`, kiểm tra mã trùng trong `set` **`O(1)`** trung bình, `bisect_left` **`O(log n)`** | `catalog.insert(pos, product)` dời tối đa `n` phần tử sang phải: **`O(n)`** | **`O(n)`** | **`O(1)`** *(tính cho mỗi lần chèn)* |

*(Thực nghiệm `check_big` trên `n = 100.000` sản phẩm với `random.Random(20)`, chạy `2.000` truy vấn `in_range` kèm `20.000` truy vấn `suggest`: hoàn tất trong **`1,01 s`** — đạt yêu cầu `< 2 s`. Mỗi lần `bisect_left` trên `100.000` sản phẩm chỉ tốn tối đa `⌈log₂ 100.000⌉ = 17` phép so sánh; phần lớn thời gian của `in_range` nằm ở thao tác sao chép lát cắt `O(k)` ra list mới.)*
