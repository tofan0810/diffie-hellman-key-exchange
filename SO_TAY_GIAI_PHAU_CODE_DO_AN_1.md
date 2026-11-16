# SỔ TAY GIẢI PHẪU CODE ĐỒ ÁN 1 — GHI CHÉP CHI TIẾT & VÍ DỤ CHẠY TAY

> **Mục đích:** Giải thích cặn kẽ từng cú pháp C/C++ mới lạ, từng hàm đã viết trong `u512.h`, `u512.cpp`, `dh.h`, `dh.cpp`, `main.cpp`, kèm **ví dụ số nhỏ chạy tay từng bước** để em chép vào vở và tự tin bảo vệ đồ án (vấn đáp).
> **Đối chiếu giáo trình:** `TÀI LIỆU MÃ HÓA MẬT MÃ.pdf` & `pseudocode-modular-operation.pdf`.

---

## PHẦN 1: TỪ ĐIỂN CÚ PHÁP C/C++ MỚI LẠ TRONG ĐỒ ÁN

### 1. Kiểu số nguyên chuẩn bit & Hậu tố `ULL`
- `uint8_t`, `uint16_t`, `uint32_t`, `uint64_t`: Số nguyên **không dấu** (*unsigned int*), cố định đúng 8 / 16 / 32 / 64 bit. (Khác với `int` hay `long` có thể đổi kích thước tùy máy Windows/Linux).
- `uint128_t` (được định nghĩa bằng `#define uint128_t __uint128_t` trong `u512.h`): Kiểu mở rộng 128-bit của trình biên dịch GCC/Clang trên CPU 64-bit. Dùng làm "bình chứa tạm" khi cộng/trừ 2 số 64-bit để không bị tràn mất bit nhớ.
- `size_t`: Kiểu số nguyên không dấu dùng cho chỉ số mảng (`i = 0..7`) và kích thước (`bitsize = 512`).
- **`1ULL` nghĩa là gì?**
  - Viết tắt của `Unsigned Long Long` (số `1` có đủ **64 bit**).
  - **Cạm bẫy chết người nếu thiếu `ULL`:** Số `1` bình thường chỉ có 32 bit! Nếu viết `1 << 40`, trình biên dịch dịch quá 32 bit sẽ gây lỗi tràn **Undefined Behavior (UB)**. Còn viết `1ULL << 40` thì số `1` rộng 64 bit nên dịch từ `0` đến `63` an toàn tuyệt đối.

### 2. Tham chiếu hằng `const uint512_t &a`
- Trong C++, một biến `uint512_t` nặng `8 × 8 = 64 bytes`.
- Nếu viết hàm `operator+(uint512_t a, uint512_t b)` (không có `&`), mỗi lần gọi hàm máy tính phải **photo copy** toàn bộ 64 bytes của `a` và `b` (rất chậm khi chạy hàng triệu vòng lặp!).
- Viết `const uint512_t &a`:
  - Dấu `&` (**tham chiếu**): Cho hàm nhìn thẳng vào biến gốc, không cần copy.
  - Từ khóa `const` (**hằng**): Khóa cứng, cam kết hàm chỉ **đọc** chứ không được phép sửa làm hỏng biến gốc của người gọi.
  - *Ẩn dụ:* Giống vào thư viện đọc sách tại chỗ (`&`) và bị cấm lấy bút viết đè lên sách (`const`).

### 3. Nạp chồng toán tử (`operator+`, `operator<`, `operator<<`...)
- Bình thường C++ chỉ biết cộng 2 số `int` (`3 + 5`), không biết cộng 2 `struct uint512_t`.
- Khi ta viết hàm có tên đặc biệt `uint512_t operator+(const uint512_t &a, const uint512_t &b)`, ta đang dạy C++: *"Hễ thấy dấu `+` nằm giữa hai biến `uint512_t` thì hãy gọi hàm này!"*
- Nhờ đó trong code sau này ta viết `a + b`, `a < b`, `rem << 1` tự nhiên như số thường.

### 4. Phép toán Bitwise (Thao tác trực tiếp trên từng công tắc `0`/`1`)

| Toán tử | Tên gọi | Tác dụng thực tế | Ví dụ trên 4 bit (`a = 1010`, `b = 1100`) |
| :---: | :--- | :--- | :--- |
| `&` | AND | Cả 2 cùng `1` mới ra `1` | `1010 & 1100 = 1000` |
| `\|` | OR | Chỉ cần 1 trong 2 là `1` thì ra `1` | `1010 \| 1100 = 1110` |
| `~` | NOT | Lật ngược hết `0 <-> 1` (tất cả 64 bit) | `~1010 = 0101` |
| `<< k` | Dịch trái | Đẩy toàn bộ bit sang trái `k` ô, nhét `0` bên phải (nhân $2^k$) | `0101 << 1 = 1010` ($5 \to 10$) |
| `>> k` | Dịch phải | Đẩy toàn bộ bit sang phải `k` ô, vứt bit rơi bên phải (chia $2^k$) | `0101 >> 1 = 0010` ($5 \to 2$) |
| `\|=` | OR gán | `x \|= y` tương đương `x = x \| y` (dùng để **bật** bit) | — |
| `&=` | AND gán | `x &= y` tương đương `x = x & y` (dùng để **tắt** bit) | — |

**4 công thức Bitwise "bỏ túi" dùng khắp đồ án:**
1. **Kiểm tra số lẻ:** `(x & 1ULL) == 1ULL` (chỉ giữ lại công tắc cuối cùng; nếu công tắc cuối = 1 thì là số lẻ).
2. **Đọc bit thứ `k`:** `(val >> k) & 1ULL` (kéo bit thứ `k` về sát lề phải rồi lọc bằng `& 1ULL`).
3. **Bật bit thứ `k` lên `1`:** `val |= (1ULL << k)` (tạo mặt nạ có đúng bit `k` là `1`, rồi đè `|` lên).
4. **Tắt bit thứ `k` về `0`:** `val &= ~(1ULL << k)` (tạo mặt nạ có đúng bit `k` là `0`, 63 bit còn lại toàn `1`, rồi lọc `&`).

### 5. Ép kiểu `(uint128_t)` và `(uint64_t)`
- `(uint128_t)a.digits[i] + b.digits[i]`: Ép `a.digits[i]` lên thùng rộng 128 bit **trước khi cộng**, để máy tính thực hiện phép cộng ở chế độ 128 bit (không bị mất bit nhớ thứ 64).
- `(uint64_t)sum`: Cắt chặt lấy đúng **64 bit thấp** của thùng 128 bit (bỏ phần tràn phía trên).

### 6. Từ khóa `static` trong `dh.cpp`
- Đứng trước **tên hàm** (`static uint64_t mod_small(...)`): Hàm này chỉ được dùng nội bộ bên trong file `dh.cpp`, giấu khỏi các file khác để tránh trùng tên.
- Đứng trước **mảng hằng trong hàm** (`static const uint64_t small_primes[]`): Mảng chỉ được tạo **1 lần duy nhất** khi chạy chương trình, không phải cấp phát lại mỗi lần gọi `generate_safe_prime`.

### 7. Con trỏ `prng_ctx *ctx`, dấu `&ctx` và mũi tên `ctx->sponge`
- Trong `main.cpp`: tạo biến `prng_ctx ctx;` (cái hộp giữ trạng thái bộ sinh số ngẫu nhiên Keccak).
- Khi gọi hàm: truyền **`&ctx`** (*địa chỉ* của cái hộp đó) vào tham số **`prng_ctx *ctx`** (*con trỏ* trỏ tới cái hộp).
- Lý do: Mỗi lần rút 1 số ngẫu nhiên, hàm phải **xoay đổi trạng thái bên trong** của `ctx` để lần sau rút ra số khác hoàn toàn! Dùng con trỏ `ctx->sponge` giúp hàm sửa thẳng vào `ctx` gốc của `main()`.
- *Nhớ nhanh:* Biến thường dùng dấu chấm (`g.digits[0]`), con trỏ dùng mũi tên (`ctx->sponge`).

### 8. Định dạng in `std::hex`, `std::setw(16)`, `std::setfill('0')`, `std::dec`
- `std::hex`: Bật chế độ in hệ thập lục phân (`0..9, a..f`).
- `std::setw(16)` + `std::setfill('0')`: Ép mỗi lần in phải đủ **16 ký tự** (vì 64 bit = 16 ký tự Hex); nếu thiếu thì lấp số `0` vào bên trái.
- `std::dec`: Trả lại chế độ in hệ thập phân bình thường (nếu quên dòng này, mọi số `cout` phía sau như thời gian `ms` sẽ bị in nhầm thành Hex!).

### 9. Include Guard (`#ifndef ... #define ... #endif`) & Phân nhánh HĐH (`#ifdef _WIN32`)
- `#ifndef U512_H ... #define U512_H ... #endif`: Khóa chống trùng lặp; nếu nhiều file cùng `#include "u512.h"` thì trình biên dịch chỉ đọc nội dung file đó đúng 1 lần.
- `#ifdef _WIN32 ... #else ... #endif`: Tự nhận diện hệ điều hành lúc biên dịch — trên Windows chạy `BCryptGenRandom`, trên Linux/macOS chạy `getrandom()`.

### 10. Đo thời gian (`std::chrono`) & Toán tử 3 ngôi (`?:`) trong `main.cpp`
- `auto t1 = std::chrono::high_resolution_clock::now();`: Từ khóa `auto` để C++ tự đoán kiểu dữ liệu thời điểm cực dài của `chrono`.
- `std::chrono::duration<double, std::milli>(t2 - t1).count()`: Quy đổi khoảng thời gian `t2 - t1` sang số thực đơn vị mili-giây (`ms`).
- `(dieu_kien ? gia_tri_dung : gia_tri_sai)`: Viết tắt gọn của `if ... else ...` ngay trong câu lệnh `cout`.

---

## PHẦN 2: GIẢI PHẪU TỪNG HÀM & VÍ DỤ SỐ NHỎ CHẠY TAY

### A. File [`u512.h`](project_01_source/src/u512.h) & [`u512.cpp`](project_01_source/src/u512.cpp) (Chặng 1 — Động cơ số lớn 512-bit)

> **Quy ước nền tảng (Little-Endian):** `digits[0]` là toa thấp nhất (hàng đơn vị), `digits[7]` là toa cao nhất.
> Giá trị thực: $X = \sum_{i=0}^{7} \text{digits}[i] \cdot (2^{64})^i$.

#### 1. [`uint512_t()`](project_01_source/src/u512.h#L17) (Constructor mặc định trong `u512.h`)
- **Chức năng:** Khi vừa khai báo `uint512_t x;`, tự động gán cả 8 toa `digits[0..7] = 0` để tránh rác bộ nhớ.

#### 2. [`operator==`](project_01_source/src/u512.cpp#L4), [`operator<`](project_01_source/src/u512.cpp#L15), [`operator>`](project_01_source/src/u512.cpp#L25), [`operator<=`](project_01_source/src/u512.cpp#L29), [`operator>=`](project_01_source/src/u512.cpp#L33)
- **Cơ chế:**
  - `==`: Duyệt từ `0 -> 7`, chỉ cần 1 toa khác nhau là `false`.
  - `<`: Duyệt ngược từ toa cao nhất **`7` xuống `0`**. Gặp toa đầu tiên khác nhau thì so luôn 2 toa đó và trả kết quả.
  - `>`, `<=`, `>=` suy ra từ `<` (`b < a`, `!(b < a)`, `!(a < b)`).
- **Ví dụ chạy tay (mô phỏng hệ 10):** So sánh `a = 4120` (`[4, 1, 2, 0]`) và `b = 3999` (`[3, 9, 9, 9]`):
  - Duyệt từ hàng cao nhất `i = 3`: thấy `4 != 3` $\implies$ trả về `4 < 3` = **`false`** ngay lập tức, không cần xét `120` và `999`.

#### 3. [`operator+`](project_01_source/src/u512.cpp#L39) (Phép cộng có nhớ)
- **Cơ chế:** Cộng từng toa từ `0 -> 7` bằng thùng 128 bit `sum = (uint128_t)a.digits[i] + b.digits[i] + carry`. Lấy 64 bit thấp vào `res.digits[i]`, đẩy bit tràn `sum >> 64` sang `carry` của toa kế tiếp.
- **Ví dụ chạy tay (coi mỗi toa là 1 chữ số hệ 10, tức $2^{64} \leftrightarrow 10$):** Tính `29 + 5`:
  - `a = [2, 9]`, `b = [0, 5]`, `carry = 0`.
  - `i = 0`: `sum = 9 + 5 + 0 = 14` $\implies$ `res[0] = 14 % 10 = 4`, `carry = 14 / 10 = 1`.
  - `i = 1`: `sum = 2 + 0 + 1 = 3` $\implies$ `res[1] = 3`, `carry = 0`.
  - Kết quả: `[3, 4]` = **`34`**.

#### 4. [`operator-`](project_01_source/src/u512.cpp#L52) (Phép trừ có mượn)
- **Cơ chế:** Chặn `if (a < b) return 0;` để chống số âm. Duyệt `0 -> 7`: tính `sub = b.digits[i] + borrow`. Nếu `a.digits[i] < sub` thì mượn $2^{64}$ (`((uint128_t)1 << 64) + a.digits[i] - sub`) và đặt `borrow = 1`; ngược lại trừ thẳng và đặt `borrow = 0`.
- **Ví dụ chạy tay (hệ 10):** Tính `34 - 5`:
  - `a = [3, 4]`, `b = [0, 5]`, `borrow = 0`.
  - `i = 0`: `sub = 5 + 0 = 5`. Thấy `4 < 5` $\implies$ mượn `10`: `res[0] = 10 + 4 - 5 = 9`, `borrow = 1`.
  - `i = 1`: `sub = 0 + 1 = 1`. Thấy `3 >= 1` $\implies$ `res[1] = 3 - 1 = 2`, `borrow = 0`.
  - Kết quả: `[2, 9]` = **`29`**.

#### 5. [`is_zero(a)`](project_01_source/src/u512.cpp#L78) & [`is_odd(a)`](project_01_source/src/u512.cpp#L89)
- **Cơ chế:**
  - `is_zero`: Cả 8 toa đều bằng `0` mới trả về `true`.
  - `is_odd`: Chỉ nhìn bit 0 của toa thấp nhất `(a.digits[0] & 1ULL) == 1ULL`.
- **Ví dụ:** Số có `digits[0] = 14` (`...1110_2`) $\to$ `14 & 1 = 0` (`false`, số chẵn). Số `digits[0] = 15` (`...1111_2`) $\to$ `15 & 1 = 1` (`true`, số lẻ).

#### 6. [`get_bit(a, i)`](project_01_source/src/u512.cpp#L95) & [`set_bit(a, i)`](project_01_source/src/u512.cpp#L101)
- **Cơ chế:** Chia 512 bit thành 8 hàng, mỗi hàng 64 bit:
  - Chỉ số toa: `i / 64`
  - Vị trí bit trong toa: `i % 64`
- **Ví dụ chạy tay:** Với bit `i = 130`:
  - Thuộc toa `130 / 64 = 2` (`digits[2]`).
  - Nằm ở vị trí bit `130 % 64 = 2` trong `digits[2]`.
  - `set_bit(a, 130)` làm `a.digits[2] |= (1ULL << 2)` (tức cộng thêm $2^2 = 4$ vào toa `2`).

#### 7. [`operator<<`](project_01_source/src/u512.cpp#L107) (Dịch trái 1 bit = Nhân 2)
- **Cơ chế:** Duyệt từ toa `0 -> 7`. Trước khi dịch toa `i`, lấy trước bit cao nhất (bit `63`) sắp tràn để làm `next_carry`. Dịch trái toa `i` rồi nhét `carry_bit` của toa trước vào bit `0`.
- **Ví dụ chạy tay (mô hình 2 toa 4-bit, giá trị $25 = 1 \cdot 16 + 9$):**
  - `a = [0001, 1001]` (`digits[1] = 1`, `digits[0] = 9`), `carry_bit = 0`.
  - `i = 0` (`1001`): bit cao nhất là `1` (`next_carry = 1`). Dịch trái thành `0010`, ghép `carry_bit = 0` $\implies$ `res[0] = 0010` (`2`). Cập nhật `carry_bit = 1`.
  - `i = 1` (`0001`): bit cao nhất là `0` (`next_carry = 0`). Dịch trái thành `0010`, ghép `carry_bit = 1` vào bit 0 $\implies$ `res[1] = 0011` (`3`).
  - Kết quả: `[0011, 0010]` = $3 \cdot 16 + 2 =$ **`50`** ($25 \times 2$!).

#### 8. [`operator>>`](project_01_source/src/u512.cpp#L124) (Dịch phải 1 bit = Chia nguyên cho 2)
- **Cơ chế:** Duyệt ngược từ toa `7 -> 0`. Lấy trước bit thấp nhất (bit `0`) sắp rơi ra làm `next_carry`. Dịch phải toa `i` rồi nhét `carry_bit` của toa cao hơn vào bit `63` (vị trí cao nhất).
- **Ví dụ chạy tay (mô hình 2 toa 4-bit, giá trị $50 = 3 \cdot 16 + 2$):**
  - `a = [0011, 0010]`, `carry_bit = 0`.
  - `i = 1` (`0011`): bit `0` là **`1`** (`next_carry = 1`). Dịch phải thành `0001`, ghép `carry_bit = 0` vào đầu $\implies$ `res[1] = 0001` (`1`). Cập nhật `carry_bit = 1`.
  - `i = 0` (`0010`): bit `0` là `0`. Dịch phải thành `0001`, ghép `carry_bit(1)` vào đầu (bit cao nhất của toa 4-bit) $\implies$ `res[0] = 1001` (`9`).
  - Kết quả: `[0001, 1001]` = $1 \cdot 16 + 9 =$ **`25`** ($50 / 2$!).

#### 9. [`print_hex(a)`](project_01_source/src/u512.cpp#L141)
- **Cơ chế:** In `"0x"`, rồi duyệt từ toa cao `7` xuống `0`, mỗi toa in đủ **16 ký tự Hex** (có đệm số `0` ở đầu).
- **Ví dụ tại sao phải đệm `0`:** Nếu `digits[1] = 0x1` và `digits[0] = 0x5`, nếu không đệm `0`, màn hình sẽ in dính thành `0x15` (sai hoàn toàn!) thay vì `0x00000000000000010000000000000005`.

---

### B. File [`dh.cpp`](project_01_source/src/dh.cpp) (Chặng 2, 3, 4 — Modulo, Nguyên tố & CSPRNG)

#### 10. [`mod_u512(x, p)`](project_01_source/src/dh.cpp#L4) — Chia lấy dư nhị phân *(Giáo trình tr. 27)*
- **Cơ chế:** Hạ từng bit của `x` từ bit `511` về bit `0` vào số dư `rem` (`rem = (rem << 1) | bit_i`). Hễ `rem >= p` thì trừ đi `p` (`rem = rem - p`).
  - **Chi tiết `overflow_bit`:** Nếu `p` lớn hơn $2^{511}$ (bit 511 bật), có lúc `rem < p` nhưng khi dịch trái `rem << 1` nó vọt qua ngưỡng 512-bit (`overflow_bit == 1`). Lúc đó giá trị thực là $2^{512} + \text{rem}$, ta lấy trừ $p$ bằng cách cộng phần bù hai $(2^{512} - p) = \sim p + 1$ để không tràn!
- **Ví dụ chạy tay (4-bit): tính `13 % 5` (`x = 1101_2`, `p = 5`):**
  - `rem = 0`
  - `i = 3` (bit `1`): `rem = (0 << 1) | 1 = 1` (< 5, giữ `1`)
  - `i = 2` (bit `1`): `rem = (1 << 1) | 1 = 3` (< 5, giữ `3`)
  - `i = 1` (bit `0`): `rem = (3 << 1) | 0 = 6` ($\ge 5 \implies$ `rem = 6 - 5 = 1`)
  - `i = 0` (bit `1`): `rem = (1 << 1) | 1 = 3` (< 5, giữ `3`)
  - Kết quả: **`3`** ($13 = 2 \cdot 5 + 3$).

#### 11. [`add_mod(x, y, p)`](project_01_source/src/dh.cpp#L38) — Cộng mô-đun chống tràn *(LƯU Ý ĐỒ ÁN 1)*
- **Cơ chế:** Đưa `a = x % p`, `b = y % p` về nhỏ hơn `p`. Thay vì tính `(a + b) >= p` (dễ tràn 512-bit), đổi vế thành `if (a >= p - b) return a - (p - b);`.
- **Ví dụ chạy tay:** Tính `add_mod(8, 7, 11)`:
  - `a = 8`, `b = 7`, `p = 11`.
  - Tính `p - b = 11 - 7 = 4`.
  - Kiểm tra `a >= p - b`: `8 >= 4` (**Đúng!**) $\implies$ trả về `8 - 4` = **`4`** (khớp $(8 + 7) \bmod 11 = 4$, mà suốt quá trình không hề tạo ra số `15` vượt ngưỡng `11`!).

#### 12. [`mul_mod(x, y, p)`](project_01_source/src/dh.cpp#L49) — Nhân mô-đun nhị phân *(Giáo trình tr. 38: `mulMod`)*
- **Cơ chế:** Tách $y = \sum y_i 2^i$. Duyệt `i = 0 -> 511`: nếu bit `i` của `y` bật thì cộng dồn `a` vào `res` (bằng `add_mod`), sau mỗi bước nhân đôi `a` bằng `add_mod(a, a, p)`.
- **Ví dụ chạy tay:** Tính `mul_mod(7, 5, 11)` (`a = 7`, `b = 5 = 0101_2`, `res = 0`):
  - `i = 0` (bit `1`): `res = (0 + 7) % 11 = 7`; nhân đôi `a = (7 + 7) % 11 = 3`.
  - `i = 1` (bit `0`): `res` giữ `7`; nhân đôi `a = (3 + 3) % 11 = 6`.
  - `i = 2` (bit `1`): `res = (7 + 6) % 11 = 2`; nhân đôi `a = (6 + 6) % 11 = 1`.
  - Kết quả: **`2`** ($35 \bmod 11 = 2$).

#### 13. [`modular_exponentiation(base, exp, mod)`](project_01_source/src/dh.cpp#L65) — Lũy thừa mô-đun *(Giáo trình tr. 38: `powerMod`)*
- **Cơ chế:** Y hệt `mul_mod`, chỉ thay `res = 1` và thay phép cộng dồn bằng nhân dồn `mul_mod`, thay nhân đôi bằng bình phương `b = mul_mod(b, b, mod)`.
- **Ví dụ chạy tay:** Tính $5^6 \bmod 23$ (`b = 5`, `exp = 6 = 0110_2`, `res = 1`):
  - `i = 0` (bit `0`): giữ `res = 1`; bình phương `b = 5^2 % 23 = 2`.
  - `i = 1` (bit `1`): `res = (1 * 2) % 23 = 2`; bình phương `b = 2^2 % 23 = 4`.
  - `i = 2` (bit `1`): `res = (2 * 4) % 23 = 8`; bình phương `b = 4^2 % 23 = 16`.
  - Các bit `3..511` đều là `0` $\implies$ Kết quả: **`8`**.

#### 14. [`random_u512_bits(ctx, bitsize, force_odd)`](project_01_source/src/dh.cpp#L82)
- **Cơ chế:** Gọi `prng_next_u64` 8 lần lấy 512 bit ngẫu nhiên chuẩn Keccak/SHAKE-128, cắt sạch các bit từ `bitsize` tới `511`, bật bit `bitsize - 1` thành `1` (để số đủ độ dài bit yêu cầu), và bật bit `0` nếu cần số lẻ.
- **Ví dụ (thu nhỏ `bitsize = 5, force_odd = true`):**
  - Sinh ngẫu nhiên ra `10110110_2`.
  - Xóa bit `5..7` $\to$ `00010110_2`.
  - Bật bit `4` (`bitsize - 1`) $\to$ `00010110_2` (nằm trong `[16..31]`, đảm bảo đủ 5 bit!).
  - Bật bit `0` (`force_odd`) $\to$ `00010111_2` = **`23`** (số lẻ 5-bit!).

#### 15. [`mod_small(a, s)`](project_01_source/src/dh.cpp#L100)
- **Cơ chế:** Chia nhanh một số 512-bit cho một số nhỏ `s` (`3..233`) bằng cách duyệt từ `digits[7]` xuống `digits[0]` giống hệt cách chia tay hồi tiểu học.
- **Ví dụ chạy tay (hệ 10):** Tính `234 % 7`:
  - `rem = 0`
  - Lấy chữ số `2`: `(0 * 10 + 2) % 7 = 2`
  - Hạ chữ số `3` ghép vào: `(2 * 10 + 3) % 7 = 23 % 7 = 2`
  - Hạ chữ số `4` ghép vào: `(2 * 10 + 4) % 7 = 24 % 7 = 3` $\implies$ dư **`3`**.
  - *(Trong code thay `10` bằng $2^{64}$, tức `(rem << 64) | a.digits[i]` nằm gọn trong `uint128_t`!)*

#### 16. [`is_prime_miller_rabin(ctx, n, k)`](project_01_source/src/dh.cpp#L109) — Kiểm tra nguyên tố xác suất
- **Cơ chế:**
  1. Loại nhanh `n < 2`, `n == 2, 3`, `n` chẵn.
  2. Tách $n - 1 = 2^r \cdot m$ ($m$ lẻ) bằng cách dịch phải `m = m >> 1` liên tục.
  3. Lặp `k = 40` vòng, mỗi vòng chọn cơ sở ngẫu nhiên $a \in [2, n - 2]$, tính $x = a^m \bmod n$. Nếu $x = 1$ hoặc $x = n - 1$ thì qua vòng; nếu không thì bình phương tối đa $r - 1$ lần để chờ gặp $n - 1$. Nếu gặp `1` trước hoặc hết vòng không gặp $n - 1$ $\implies$ **chắc chắn hợp số** (`false`).
- **Ví dụ chạy tay tại sao Miller-Rabin "bắt sống" hợp số giả nguyên tố `n = 341 = 11 × 31` với `a = 2`:**
  - Nếu chỉ thử Fermat $2^{340} \bmod 341$, kết quả ra `1` (bị lừa tưởng là nguyên tố!).
  - Nhưng Miller-Rabin tách $341 - 1 = 340 = 2^2 \cdot 85$ ($r = 2, m = 85$).
  - Tính $x = 2^{85} \bmod 341 = \mathbf{32}$ (không phải `1`, không phải `340`).
  - Bình phương 1 lần ($r - 1 = 1$): $x = 32^2 \bmod 341 = 1024 \bmod 341 = \mathbf{1}$!
  - Gặp `1` mà trước đó `x` là `32` ($\neq 340$) $\implies$ vi phạm tính chất trường số nguyên tố ($x^2 \equiv 1$ chỉ có nghiệm $\pm 1$) $\implies$ **tóm cổ ngay `341` là hợp số!**

#### 17. [`generate_safe_prime(ctx, bitsize)`](project_01_source/src/dh.cpp#L164) *(Giáo trình tr. 53–55)*
- **Cơ chế 3 tầng lọc tốc độ:**
  1. Sinh ứng viên lẻ $q$ có `bitsize - 1` bit (với 512-bit thì $q$ có 511 bit, nhân đôi cộng 1 lên $p = 2q + 1$ thành đúng 512 bit!).
  2. **Bộ lọc 50 số nhỏ:** Gọi `rem_q = mod_small(q, sp)`. Nếu `rem_q == 0` (tức $q$ chia hết cho `sp`) **hoặc** `(2 * rem_q + 1) % sp == 0` (tức $p = 2q + 1$ chia hết cho `sp`) $\implies$ loại ngay lập tức không cần gọi Miller-Rabin!
  3. Chạy `is_prime_miller_rabin` cho $q$ $\to$ đạt mới tính `p = (q << 1) + 1` và kiểm tra tiếp `is_prime_miller_rabin(p)`.

#### 18. [`generate_private_key(ctx, p)`](project_01_source/src/dh.cpp#L207) *(Giáo trình tr. 52)*
- **Cơ chế:** Sinh số ngẫu nhiên 512 bit `rand_val`, tính `mod_u512(rand_val, p - 3) + 2`.
- **Ví dụ nhỏ với `p = 23`:**
  - Yêu cầu khóa riêng $a \in [2, p - 2] = [2, 21]$.
  - Lấy `p - 3 = 20`. Khi chia dư `rand_val % 20`, kết quả luôn nằm trong `[0, 19]`.
  - Cộng thêm `2` $\implies$ kết quả rơi chính xác vào **`[2, 21]`**!

---

### C. File [`main.cpp`](project_01_source/src/main.cpp#L7) (Chặng 5 — Giao thức Diffie-Hellman hoàn chỉnh)

1. **Khởi tạo CSPRNG:** Xin 32 bytes entropy thật từ hệ điều hành (`randombytes`) để gieo hạt (`prng_seed`) cho SHAKE-128.
2. **Pha (I) — Tham số công khai:** Sinh Safe Prime $p$ (512-bit), đặt $g = 2$.
3. **Pha (II) — Trao đổi công khai:** Alice sinh bí mật $a$, tính $A = g^a \bmod p$; Bob sinh bí mật $b$, tính $B = g^b \bmod p$.
4. **Pha (III) — Tính bí mật chung & Kiểm chứng:** Alice tính $s_A = B^a \bmod p$, Bob tính $s_B = A^b \bmod p$, so sánh `alice_secret == bob_secret` và in kết quả đo thời gian.

---

### D. Thư viện CSPRNG có sẵn của giảng viên ([`lib/fips202/prng.cpp`](project_01_source/lib/fips202/prng.cpp))

> *Lưu ý:* Đây là bộ 5 hàm trong [`prng.cpp`](project_01_source/lib/fips202/prng.cpp) mà chương trình của mình gọi tới (khác với [`main_prng.cpp`](project_01_source/src/main_prng.cpp) mẫu dùng `"seed"` cố định chỉ để thử nghiệm, bài chính [`main.cpp`](project_01_source/src/main.cpp#L10-L13) dùng `randombytes` lấy entropy thật).

#### 19. [`randombytes(out, outlen)`](project_01_source/lib/fips202/prng.cpp#L5)
- **Cơ chế:** Xin `outlen` byte ngẫu nhiên thật từ nhân hệ điều hành (phần cứng/tiếng ồn chuột/phím/ngắt CPU):
  - Trên **Windows** (`#ifdef _WIN32`): gọi `BCryptGenRandom`.
  - Trên **Linux/macOS**: gọi `getrandom()` (lặp lại nếu bị ngắt `EINTR`).
- **Ví dụ:** Trong `main.cpp`, ta xin `32` byte (`256` bit) làm "hạt giống" (`seed`) đầu vào.

#### 20. [`prng_seed(ctx, seed, seedlen)`](project_01_source/lib/fips202/prng.cpp#L25) — Mô hình "Bọt biển" (Sponge) của SHAKE-128
- **Ẩn dụ thực tế:** Hãy tưởng tượng `ctx->sponge` như một **miếng bọt biển** SHA-3/Keccak:
  1. `shake128_init`: Vắt khô miếng bọt biển (đưa trạng thái về sạch).
  2. `shake128_absorb`: Cho miếng bọt biển **hút** `32` byte `seed` vào.
  3. `shake128_finalize`: Đóng nắp hoàn tất pha nạp hạt giống.

#### 21. [`prng_next_u16(ctx)`](project_01_source/lib/fips202/prng.cpp#L32), [`prng_next_u32(ctx)`](project_01_source/lib/fips202/prng.cpp#L39), [`prng_next_u64(ctx)`](project_01_source/lib/fips202/prng.cpp#L46)
- **Cơ chế:** Mỗi lần cần số ngẫu nhiên 16 / 32 / 64 bit, ta **vắt (`shake128_squeeze`)** ra đúng 2 / 4 / 8 byte từ miếng bọt biển rồi ghép lại theo thứ tự **Little-Endian** (`buf[0]` là byte thấp nhất, `buf[i] << (8 * i)`).
- **Ví dụ chạy tay `prng_next_u16`:** Giả sử bọt biển vắt ra `buf[0] = 0x34`, `buf[1] = 0x12`:
  - `buf[1] << 8` = `0x1200`
  - Ghép OR: `0x0034 | 0x1200` = **`0x1234`**!
- **Liên hệ trực tiếp code của trò:** Trong [`random_u512_bits`](project_01_source/src/dh.cpp#L85-L86), ta gọi `prng_next_u64(&ctx)` đúng **8 lần** để vắt đủ `8 × 64 = 512` bit ngẫu nhiên mà không bao giờ phải tự xin `randombytes` liên tục từ OS (vừa nhanh vừa chuẩn FIPS 202!).

---

## PHẦN 3: BỘ CÂU HỎI "TỦ" VẤN ĐÁP (CHÉP CUỐI VỞ)

1. **Hỏi:** *Tại sao không dùng `rand()` của C++ mà phải dùng `fips202` (`SHAKE-128`)?*
   **Đáp:** `rand()` dùng thuật toán tuyến tính LCG, chỉ cần biết vài giá trị đầu ra là kẻ tấn công đoán được toàn bộ khóa bí mật $a, b$. Còn `fips202` là CSPRNG dựa trên hàm băm SHA-3/Keccak có tính không thể dự đoán bit tiếp theo (*Next-bit Unpredictability*).
2. **Hỏi:** *Tại sao phải sinh Safe Prime $p = 2q + 1$ thay vì số nguyên tố bình thường?*
   **Đáp:** Vì bậc của nhóm $\mathbb{Z}_p^*$ là $p - 1 = 2q$. Theo Định lý Lagrange *(tr. 55)*, mọi nhóm con chỉ có bậc trong `{1, 2, q, 2q}`, triệt tiêu hoàn toàn tấn công Pohlig-Hellman (chia nhỏ bài toán DLP trên các ước nguyên tố nhỏ).
3. **Hỏi:** *Tại sao trong `AddMod(x, y, p)` không viết `if (x + y >= p)`?*
   **Đáp:** Vì $x, y < p$ tiệm cận $2^{512}$, phép cộng `x + y` có thể bị tràn bit thứ 512 làm sai kết quả. Chuyển vế sang `x >= p - y` thì mọi số trung gian luôn nằm gọn dưới $p$.
4. **Hỏi:** *Tại sao sinh Safe Prime 512-bit lại nhanh (~25 giây) thay vì treo hàng tiếng?*
   **Đáp:** Nhờ tầng lọc chia thử 50 số nguyên tố nhỏ bằng `mod_small` cho cả $q$ và $2q + 1$, loại bỏ ~85–90% hợp số ngay lập tức trước khi gọi thuật toán `Miller-Rabin` tốn kém.
5. **Hỏi:** *Nếu dùng Diffie-Hellman thuần như đồ án này ngoài thực tế, lỗ hổng lớn nhất là gì?*
   **Đáp:** Giao thức DH thuần không xác thực danh tính hai bên gửi $A, B$, nên dễ bị tấn công **Kẻ đứng giữa (Man-in-the-Middle)**. Trong thực tế (như TLS 1.3), phải kết hợp DH với Chữ ký số / Chứng chỉ X.509 để xác thực.
6. **Hỏi:** *Tại sao cần `uint512_t` thay vì `uint64_t`? (Biểu diễn số lớn)*
   **Đáp:** `uint64_t` chỉ biểu diễn tối đa $2^{64} - 1 \approx 1.84 \times 10^{19}$, quá nhỏ nên kẻ tấn công có thể giải bài toán Logarit rời rạc (DLP) chỉ trong vài giây. Do đó phải ghép 8 thanh ghi 64-bit (`uint64_t digits[8]`) theo thứ tự Little-Endian để biểu diễn số nguyên không dấu 512-bit ($X = \sum_{i=0}^{7} \text{digits}[i] \cdot 2^{64i}$).
7. **Hỏi:** *Tại sao phép cộng cần `carry` và phép trừ cần `borrow`? (Số học nhiều word)*
   **Đáp:** Vì số 512-bit bị chia thành 8 "toa" 64-bit độc lập. Khi cộng 2 toa vượt quá $2^{64} - 1$, bit tràn thứ 64 (`carry`) phải được đẩy sang toa kế tiếp (`i + 1`); ngược lại khi trừ mà `a.digits[i] < b.digits[i] + borrow`, ta phải mượn $2^{64}$ (`borrow = 1`) từ toa cao hơn (`i + 1`) để phép trừ không bị sai lệch trên toàn số.
8. **Hỏi:** *Làm sao nhân hai số 512-bit mà không tràn? (Binary Add-and-Shift)*
   **Đáp:** Không nhân trực tiếp vì tích $a \cdot b$ lên tới 1024-bit. Trong `mul_mod(x, y, p)`, ta phân rã $b = \sum b_i 2^i$ rồi duyệt từng bit $i$ từ $0 \to 511$: nếu $b_i = 1$ thì cộng dồn `add_mod(res, a, p)`, sau mỗi bước nhân đôi `a = add_mod(a, a, p)`. Nhờ `add_mod` luôn rút gọn modulo $p$, mọi giá trị trung gian nằm gọn trong 512-bit *(Giáo trình tr. 38)*.
9. **Hỏi:** *Tại sao Square-and-Multiply nhanh hơn cách nhân thông thường? (Modular exponentiation)*
   **Đáp:** Nhân lặp $g^a \pmod p$ theo kiểu $g \cdot g \cdots g$ mất $O(a) \approx 2^{512}$ phép nhân (bất khả thi). Thuật toán Bình phương và Nhân (`modular_exponentiation`) phân tích số mũ $a$ thành nhị phân, chỉ cần $O(\log_2 a) = 512$ bước bình phương và tối đa 512 phép `mul_mod` — biến việc bất khả thi thành vài chục mili-giây *(Giáo trình tr. 38)*.
10. **Hỏi:** *Tại sao Fermat test không đủ để kiểm tra số nguyên tố? (Carmichael và pseudoprime)*
    **Đáp:** Định lý Fermat nhỏ chỉ là điều kiện cần ($p$ nguyên tố $\implies a^{p-1} \equiv 1 \pmod p$), không phải điều kiện đủ. Tồn tại các hợp số giả nguyên tố Fermat (như $341 = 11 \times 31$ ở cơ sở $a=2$) và đặc biệt là **số Carmichael** (như $561 = 3 \times 11 \times 17$) vượt qua phép thử Fermat với mọi cơ sở $a$ nguyên tố cùng nhau với $n$.
11. **Hỏi:** *Tại sao Miller-Rabin chạy $k = 40$ vòng? (Xác suất sai $4^{-40}$)*
    **Đáp:** Mỗi vòng thử độc lập với cơ sở ngẫu nhiên $a$ có xác suất một hợp số lọt qua tối đa là $1/4$. Chạy $k = 40$ vòng độc lập giảm xác suất sai sót xuống tối đa $(1/4)^{40} = 4^{-40} = 2^{-80} < 10^{-24}$, đáp ứng chuẩn an toàn mật mã thực tế.
12. **Hỏi:** *Tại sao cần kiểm tra cả $p$ và $q$ khi sinh Safe Prime? (An toàn nhóm)*
    **Đáp:** Nếu chỉ $p$ nguyên tố mà $q = (p-1)/2$ là hợp số có nhiều ước nhỏ, bậc nhóm $p-1 = 2q$ vẫn bị phân rã thành nhiều nhóm con nhỏ và bị tấn công Pohlig-Hellman. Kiểm tra cả $q$ và $p$ đều nguyên tố đảm bảo nhóm $\mathbb{Z}_p^*$ chỉ có duy nhất một nhóm con lớn bậc nguyên tố $q$ *(Định lý Lagrange, tr. 55)*.
13. **Hỏi:** *`SHAKE-128` có phải CSPRNG không? (XOF và DRBG)*
    **Đáp:** Bản chất `SHAKE-128` (FIPS 202) là hàm đầu ra mở rộng (**XOF** - *eXtendable-Output Function*) dựa trên cấu trúc Sponge của Keccak. Khi được nạp seed entropy thật từ hệ điều hành (`BCryptGenRandom` / `getrandom`) ở pha Absorb rồi trích xuất liên tục ở pha Squeeze, nó hoạt động như một bộ sinh số ngẫu nhiên xác định an toàn mật mã (**DRBG / CSPRNG**), thỏa mãn tính không thể dự đoán bit tiếp theo.
14. **Hỏi:** *Tại sao khóa riêng phải nằm trong $[2, p-2]$? (Không gian khóa DH)*
    **Đáp:** Loại bỏ các giá trị tầm thường: $0$ (cho $g^0 \equiv 1$), $1$ (cho $g^1 \equiv g$, lộ khóa công khai tầm thường), và $p - 1$ (do $g^{p-1} \equiv 1 \pmod p$ theo Fermat nhỏ). Trong `generate_private_key`, công thức `mod_u512(rand_val, p - 3) + 2` ép chặt khóa vào $[2, p - 2]$.
15. **Hỏi:** *Tại sao Alice và Bob tính ra cùng một bí mật chung? (Tính chất lũy thừa mô-đun)*
    **Đáp:** Vì phép lũy thừa mô-đun có tính giao hoán theo số mũ: Alice tính $s_A = B^a \bmod p = (g^b)^a \bmod p = g^{ab} \bmod p$, còn Bob tính $s_B = A^b \bmod p = (g^a)^b \bmod p = g^{ab} \bmod p$. Hai biểu thức đồng dư tuyệt đối với nhau trong nhóm nhân $\mathbb{Z}_p^*$ *(Giáo trình tr. 52–53)*.
