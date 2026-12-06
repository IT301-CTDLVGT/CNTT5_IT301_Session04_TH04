# Phân tích và thiết kế: tiền điện bậc thang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1.1. Xem tiền điện tất cả các hộ** | `sub_choice = "1"` (`str`) | Mỗi hộ một dòng: `<mã> \| <tên> \| <kWh> kWh \| <tiền>` (ví dụ `PE001 \| Nguyễn Văn Hòa \| 230 kWh \| 505.350đ`) | **Bẫy 1 (ranh giới bậc):** `50 kWh` chỉ tính bậc 1 (`94.650đ`), `51 kWh` tách `50` ở bậc 1 + `1` ở bậc 2 (`96.606đ`), trên `400 kWh` tính hết phần dư ở bậc 6.<br>**Bẫy 2 (không dùng điện):** `0 kWh` in `0 kWh \| 0đ`. |
| **1.2. Chi tiết bậc của một hộ** | `sub_choice = "2"` (`str`), `raw_code` (`str`, không phân biệt hoa thường, có thể có khoảng trắng hai đầu) | Từng bậc có dùng điện: `Bậc <i>: <kWh> kWh = <tiền>` (từ bậc 1 trở đi). | **Bẫy 2 (`0 kWh`):** In `Tháng này không dùng điện.` (không in bậc nào).<br>**Bẫy 3 (mã không tồn tại):** `Lỗi: Không có khách hàng <MÃ>`. |
| **1 (Menu phụ sai)** | `sub_choice` khác `"1"`, `"2"` (`str`) | — | **Bẫy 4:** `Lựa chọn không hợp lệ.` |
| **2. Ghi chỉ số mới** | `code` (`str`), `reading_text` (`str`) | Cập nhật `customer[3]` và in `Đã ghi <MÃ>: <kWh> kWh, <tiền>.` (cho phép chỉ số mới bằng chỉ số cũ → `0 kWh, 0đ`). | **Bẫy 3 (mã không tồn tại):** `Lỗi: Không có khách hàng <MÃ>`.<br>**Bẫy 3 (chỉ số âm, rỗng hoặc chứa chữ cái như `-5`, `1o0`):** `Lỗi: Chỉ số phải là số nguyên không âm`.<br>**Bẫy 3 (chỉ số mới < chỉ số cũ):** `Lỗi: Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)`. Mọi trường hợp lỗi đều giữ nguyên dữ liệu. |
| **3. Tổng tiền cả tổ** | Không cần nhập thêm | `Tổng tiền điện cả tổ: <tổng tiền>` | Danh sách rỗng trả về `0đ`; không làm thay đổi dữ liệu gốc. |
| **4. Hộ dùng nhiều điện nhất** | Không cần nhập thêm | `Dùng nhiều nhất: <mã> - <tên> (<kWh> kWh)` (nếu nhiều hộ bằng nhau thì lấy hộ đứng trước trong danh sách) | Nếu danh sách rỗng in `Chưa có hộ khách hàng nào.`; không làm thay đổi dữ liệu gốc. |
| **5. Thoát** | `choice = "5"` (`str`) | `Đã chốt sổ ghi điện. Tạm biệt!` và kết thúc chương trình. | — |
| **Menu chính sai** | `choice` khác `"1"`..`"5"` (`str`) | — | **Bẫy 4:** `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu chính. |

## 2. Luồng chương trình

```text
BẮT ĐẦU
  customers <- make_customers()   # Khởi tạo 4 hộ mẫu PE001..PE004

  LẶP VÔ HẠN:
    In menu chính (1..5)
    choice <- đọc chuỗi từ bàn phím, bỏ khoảng trắng hai đầu

    NẾU choice == "1":
      In menu phụ: "1. Tất cả các hộ  2. Chi tiết bậc của một hộ"
      sub_choice <- đọc cách xem
      NẾU sub_choice == "1":
        VỚI MỖI customer TRONG customers:
          kwh <- usage(customer)
          amount <- bill(kwh, TIERS)
          In "<mã> | <tên> | <kwh> kWh | <money(amount)>"
      NẾU KHÔNG THÌ NẾU sub_choice == "2":
        Đọc raw_code; chuẩn hóa code <- raw_code.strip().upper()
        Tìm customer có customer[0] == code
        NẾU không tìm thấy:
          In "Lỗi: Không có khách hàng " + code
        NGƯỢC LẠI:
          details <- breakdown(usage(customer), TIERS)
          NẾU details rỗng:
            In "Tháng này không dùng điện."
          NGƯỢC LẠI:
            VỚI MỖI (level, tier_kwh, tier_cost) TRONG details:
              In "Bậc <level>: <tier_kwh> kWh = <money(tier_cost)>"
      NGƯỢC LẠI:
        In "Lựa chọn không hợp lệ."

    NẾU KHÔNG THÌ NẾU choice == "2":
      Đọc code, reading_text
      THỬ:
        customer <- update_reading(customers, code, reading_text)
        kwh <- usage(customer)
        amount <- bill(kwh, TIERS)
        In "Đã ghi <mã>: <kwh> kWh, <money(amount)>."
      BẮT ValueError e:
        In "Lỗi: " + e

    NẾU KHÔNG THÌ NẾU choice == "3":
      total <- total_bill(customers, TIERS)
      In "Tổng tiền điện cả tổ: " + money(total)

    NẾU KHÔNG THÌ NẾU choice == "4":
      top <- top_user(customers)
      NẾU top là None:
        In "Chưa có hộ khách hàng nào."
      NGƯỢC LẠI:
        In "Dùng nhiều nhất: <mã> - <tên> (<usage(top)> kWh)"

    NẾU KHÔNG THÌ NẾU choice == "5":
      In "Đã chốt sổ ghi điện. Tạm biệt!"
      THOÁT vòng lặp

    NGƯỢC LẠI:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
KẾT THÚC
```

## 3. Bốn hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `bill(kwh, tiers)` | `kwh <= 0` hoặc `tiers` rỗng (`not tiers`) → trả về `0`. | Lấy bậc đầu `(limit, unit_price) = tiers[0]`. Số kWh tính ở bậc này: `used = kwh` nếu `limit is None` hoặc `kwh <= limit`, ngược lại `used = limit`. Trả về `used * unit_price + bill(kwh - used, tiers[1:])`. | Mỗi lần gọi đệ quy, danh sách `tiers` ngắn đi 1 bậc (`tiers[1:]`) và `kwh` giảm đi `used > 0`. Vì số bậc hữu hạn (6 bậc) nên chắc chắn đạt `kwh <= 0` hoặc `tiers == []` và dừng. |
| `breakdown(kwh, tiers, level=1)` | `kwh <= 0` hoặc `tiers` rỗng → trả về `[]`. | Lấy `(limit, unit_price) = tiers[0]`, tính `used` và `cost = used * unit_price`. Trả về `[(level, used, cost)] + breakdown(kwh - used, tiers[1:], level + 1)`. | Mỗi tầng giảm 1 bậc trong `tiers` và giảm `kwh` xuống tối đa về `0`; số bậc hữu hạn nên chắc chắn đạt điều kiện cơ sở và dừng. |
| `total_bill(customers, tiers)` | `customers` rỗng (`not customers`) → trả về `0`. | Tính tiền điện hộ đầu `bill(usage(customers[0]), tiers)` rồi cộng với `total_bill(customers[1:], tiers)`. | Mỗi tầng danh sách `customers` bớt đi 1 phần tử (`customers[1:]`). Độ dài ban đầu hữu hạn không âm nên chắc chắn tiến về `[]` và dừng. |
| `top_user(customers)` | `customers` rỗng → trả về `None`; `len(customers) == 1` → trả về `customers[0]`. | Gọi đệ quy `best_rest = top_user(customers[1:])`. Nếu `usage(customers[0]) >= usage(best_rest)` trả về `customers[0]` (ưu tiên hộ đứng trước khi bằng nhau), ngược lại trả về `best_rest`. | Mỗi lần gọi đệ quy, độ dài `customers` giảm đi 1 phần tử (`customers[1:]`). Với danh sách không rỗng hữu hạn, độ dài chắc chắn giảm về `1` và dừng. |

Chạy tay `bill(230, TIERS)`:

| Tầng | kWh còn lại | Bậc (định mức, đơn giá) | kWh tính ở bậc | Tiền bậc |
|---|---|---|---|---|
| 1 | `230` | Bậc 1 `(50, 1.893)` | `50` | `50 × 1.893 = 94.650đ` |
| 2 | `180` | Bậc 2 `(50, 1.956)` | `50` | `50 × 1.956 = 97.800đ` |
| 3 | `130` | Bậc 3 `(100, 2.271)` | `100` | `100 × 2.271 = 227.100đ` |
| 4 | `30` | Bậc 4 `(100, 2.860)` | `30` | `30 × 2.860 = 85.800đ` |
| 5 | `0` | *(điều kiện cơ sở `kwh <= 0`)* | `0` | `0đ` |

**Tổng cộng khi quay lui:** `94.650 + 97.800 + 227.100 + 85.800 + 0 = 505.350đ`.

## 4. Độ sâu đệ quy

- **Độ sâu đệ quy của `bill(kwh, tiers)` phụ thuộc vào số bậc (`len(tiers)`), KHÔNG phụ thuộc vào số `kwh`:**
  - Mỗi tầng đệ quy xử lý trọn vẹn một bậc giá (không trừ từng 1 kWh).
  - Với bảng giá EVN gồm 6 bậc (`len(TIERS) == 6`), dù hộ dùng `100.000 kWh` hay `10.000.000 kWh`, độ sâu đệ quy tối đa chỉ là `6 + 1 = 7` tầng — tức $O(B)$ với $B$ là số bậc (hằng số $O(1)$ khi số bậc cố định).
- **Độ sâu đệ quy của `total_bill(customers, tiers)` (và `top_user(customers)`) phụ thuộc tuyến tính vào số hộ $n$:**
  - Mỗi tầng xử lý 1 hộ trong danh sách `customers`, nên độ sâu ngăn xếp là $n + 1$ (độ phức tạp không gian ngăn xếp $O(n)$).
- **Khi tổ có 2.000 hộ thì sao?**
  - Giới hạn độ sâu đệ quy mặc định của Python (`sys.getrecursionlimit()`) là **1.000** khung gọi hàm.
  - Với 2.000 hộ, `total_bill` (và `top_user`) cần khoảng 2.001 khung ngăn xếp, vượt quá giới hạn mặc định nên chương trình sẽ văng lỗi **`RecursionError: maximum recursion depth exceeded`**.
  - **Hướng xử lý thực tế:** Trong sản xuất với dữ liệu lớn, nên dùng vòng lặp (độ sâu ngăn xếp $O(1)$), hoặc nếu vẫn cần dùng đệ quy thì chia đôi danh sách theo kiểu **chia để trị** (`mid = len(customers) // 2`, cộng kết quả hai nửa) để giảm độ sâu ngăn xếp xuống $O(\log_2 n)$ — với 2.000 hộ chỉ còn khoảng `12` tầng.
