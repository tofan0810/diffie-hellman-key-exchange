# LỘ TRÌNH THỰC CHIẾN 5 CHẶNG — ĐỒ ÁN 1: DIFFIE-HELLMAN 512-BIT

> **Mục tiêu:** Tự tay xây dựng hệ thống trao đổi khóa Diffie-Hellman ($\ge 512$ bit) bằng C++14 thuần (không thư viện số lớn ngoài), nắm vững từ bản chất toán học đến từng dòng code và sẵn sàng cho phần Báo cáo + Vấn đáp.
> **Tài liệu đối chiếu xuyên suốt:**
> - Giáo trình chuẩn: `TÀI LIỆU MÃ HÓA MẬT MÃ.pdf`
> - Đề bài & Quy định: `ĐỒ ÁN 1/yêu cầu và tài liệu tham khảo/Lab01.pdf`
> - Mã giả chống tràn: `ĐỒ ÁN 1/yêu cầu và tài liệu tham khảo/pseudocode-modular-operation.pdf`
> - Ghi chú bổ sung: `ĐỒ ÁN 1/yêu cầu và tài liệu tham khảo/LƯU Ý ĐỒ ÁN 1.txt`

---

## Chặng 0: Môi trường & 4 Mảnh Nền Tảng (Đã hoàn tất ✅)

- **Môi trường Windows (`project_01_source`):**
  - Đã thêm `#ifdef _WIN32` (`BCryptGenRandom`) vào `lib/fips202/prng.h` và `lib/fips202/prng.cpp` (vẫn giữ nguyên nhánh `getrandom()` cho Linux/macOS khi thầy chấm).
  - Chạy test nhanh bằng `.\run.bat`.
- **4 mảnh kiến thức gốc:**
  1. **Bit & Thanh ghi:** 1 bit = 1 công tắc (`0`/`1`), `uint64_t` = 64 công tắc; dịch trái `<< 1` là nhân 2, dịch phải `>> 1` là chia 2.
  2. **Số học Mô-đun (tr. 27, tr. 144):** Phép chia Euclid $a = q \cdot b + r$, chia dư từng bước để không phình số.
  3. **Nhóm $\mathbb{Z}_p^*$, Định lý Lagrange & Generator (tr. 28, 53–57):** $O(H) \mid O(G)$, Safe Prime $p = 2q + 1$ triệt tiêu nhóm con nhỏ (chống Pohlig-Hellman), kiểm tra phần tử sinh qua mốc $g^{(p-1)/q_i} \not\equiv 1 \pmod p$.
  4. **Giao thức Diffie-Hellman (tr. 52–53):** 3 pha thiết lập, trao đổi công khai $A, B$, và tính bí mật chung $s_A = s_B = g^{ab} \pmod p$.

---

## Chặng 1: Động Cơ Số Lớn (`uint512_t`)

### 1. Đối chiếu giáo trình & tài liệu
- `TÀI LIỆU MÃ HÓA MẬT MÃ.pdf` — **Chương 2: Cơ sở số học (tr. 27–28)** & **Phụ lục A1: Số nguyên (tr. 136)**.
- `ĐỒ ÁN 1/project_01_source/src/u512_sample.h` (`struct uint512_t { uint64_t digits[8]; };`).

### 2. Ý tưởng trực quan
- Ghép **8 toa tàu `uint64_t`** nối đuôi nhau theo quy ước **Little-Endian**:
  - `digits[0]` là toa thấp nhất (trọng số $2^0$).
  - `digits[7]` là toa cao nhất (trọng số $(2^{64})^7 = 2^{448}$).
- Giá trị toán học: $X = \sum_{i=0}^{7} \text{digits}[i] \cdot (2^{64})^i$.

### 3. Danh sách việc cần code (trong `u512.h` / `u512.cpp`)
- [ ] **Toán tử so sánh:** `==`, `!=`, `<`, `>`, `<=`, `>=` (duyệt từ `digits[7]` xuống `digits[0]`).
- [ ] **Phép cộng (`operator+`):** Cộng từng word từ `0` đến `7` kèm biến `carry` (0 hoặc 1).
- [ ] **Phép trừ (`operator-`):** Trừ từng word từ `0` đến `7` kèm biến `borrow` (0 hoặc 1), đảm bảo $a \ge b$.
- [ ] **Thao tác bit phục vụ Modulo & Miller-Rabin:**
  - `get_bit(i)` ($i \in [0, 511]$): kiểm tra bit thứ $i$ đang bật hay tắt.
  - `set_bit(i)` / `is_odd()` / `is_zero()`.
  - Dịch trái 1 bit (`<< 1`): đẩy bit cao nhất (bit 63) của `digits[i]` sang bit 0 của `digits[i+1]`.
  - Dịch phải 1 bit (`>> 1`): đẩy bit thấp nhất (bit 0) của `digits[i]` sang bit 63 của `digits[i-1]`.
- [ ] **Hàm in & đọc số (Hex):** In đủ 16 ký tự Hex mỗi word (`std::setw(16) << std::setfill('0')`) để không bị mất số 0 dẫn đầu khi debug.

### 4. Bẫy & Test Case bắt buộc vượt qua
- **Bẫy 1 (Mất carry):** `A = 0xFFFFFFFFFFFFFFFF` + `B = 1` $\implies$ `digits[0]` phải về `0`, `digits[1]` thành `1`.
- **Bẫy 2 (Bẫy `sum == a`):** `a.digits[i] = 0xFFFFFFFFFFFFFFFF`, `b.digits[i] = 0xFFFFFFFFFFFFFFFF`, `carry = 1`.
- **Bẫy 3 (Chuỗi carry lan 8 word):** `A = 2^512 - 1` (cả 8 word toàn `F`) + `1` $\implies$ về `0` (hoặc báo tràn rõ ràng).
- **Bẫy 4 (Underflow phép trừ):** Kiểm tra `0 - 1` hoặc `a < b` trước khi trừ.

---

## Chặng 2: Bộ Phép Toán Mô-Đun Chống Tràn (Non-Overflow Modular Engine)

### 1. Đối chiếu giáo trình & tài liệu
- `TÀI LIỆU MÃ HÓA MẬT MÃ.pdf` — **Chương 2: `mulMod` & `powerMod` (tr. 38)** và **Phép chia Euclid (tr. 27)**.
- `pseudocode-modular-operation.pdf` & `LƯU Ý ĐỒ ÁN 1.txt`.

### 2. Ý tưởng trực quan
- Không bao giờ nhân $x \cdot y$ trực tiếp (vì sẽ cần tới 1024-bit).
- Dùng biểu diễn nhị phân $y = \sum y_i 2^i$ kết hợp tính chất $x \cdot 2^{i+1} \equiv 2(x \cdot 2^i) \pmod p$ (chỉ cần dịch bit + cộng mô-đun!).

### 3. Danh sách việc cần code
- [ ] **`mod(x, y)` (Chia lấy dư nhị phân):** Duyệt bit của $x$ từ bit cao nhất (`511`) về `0`; mỗi bước `rem = (rem << 1) | bit_i`; nếu `rem >= y` thì `rem = rem - y`.
- [ ] **`AddMod(x, y, p)`:** Rút gọn `x = x % p`, `y = y % p`. Nếu `x >= p - y` trả về `x - (p - y)`, ngược lại trả về `x + y`.
- [ ] **`MultMod(x, y, p)` (Binary Add-and-Shift):** Duyệt từng bit của $y$ từ `0` đến `511`: nếu bit bật thì `ret = AddMod(ret, x, p)`, sau đó `x = AddMod(x, x, p)`.
- [ ] **`ExpMod(x, y, p)` (Square-and-Multiply):** Khởi tạo `ret = 1`, `base = x % p`; duyệt bit của $y$: nếu bit bật thì `ret = MultMod(ret, base, p)`, sau đó `base = MultMod(base, base, p)`.

### 4. Ví dụ chạy tay & Test Case
- **Chạy tay kiểm chứng:** Tính `ExpMod(5, 6, 23)` bằng tay ($5^6 \bmod 23 = 8$) rồi so khớp với kết quả hàm C++.
- **Trường hợp biên:** `y = 0` $\implies$ `MultMod` phải trả `0`, `ExpMod` phải trả `1` (với $p > 1$). `x >= p` vẫn phải tự rút gọn đúng.

---

## Chặng 3: Kiểm Tra Nguyên Tố Miller-Rabin & Sinh Safe Prime

### 1. Đối chiếu giáo trình & tài liệu
- `TÀI LIỆU MÃ HÓA MẬT MÃ.pdf` — **Số nguyên tố (tr. 28)**, **Cấu trúc nhóm & Định lý Lagrange (tr. 53–55)**, **Tiêu chí Generator (tr. 57)**.
- `Lab01.pdf` — Mục 2.2 (tr. 3).

### 2. Bản chất toán học
- **Miller-Rabin:** Phân rã $p - 1 = 2^r \cdot m$ ($m$ lẻ). Chọn $k \ge 40$ cơ sở ngẫu nhiên $a \in [2, p-2]$. Kiểm tra $a^m \bmod p$ và bình phương liên tiếp tối đa $r - 1$ lần để tìm $p - 1$. Xác suất sai số $< 4^{-40} \approx 2^{-80}$.
- **Safe Prime ($p = 2q + 1$):** Cấp nhóm $\mathbb{Z}_p^*$ là $2q$ $\implies$ theo Định lý Lagrange, chỉ có các ước $\{1, 2, q, 2q\}$, triệt tiêu hoàn toàn tấn công Pohlig-Hellman.

### 3. Danh sách việc cần code
- [ ] **`is_prime_miller_rabin(n, k = 40)`:** Xử lý biên $n < 2$, $n = 2, 3$, số chẵn, phân rã $2^r \cdot m$, chạy $k$ vòng cơ sở $a$.
- [ ] **Bộ lọc sàng số nguyên tố nhỏ (Pre-filter — Bắt buộc để không treo máy):**
  - Tạo mảng ~100–500 số nguyên tố nhỏ đầu tiên (`3, 5, 7, 11, ...`).
  - Khi sinh ứng viên lẻ $q$, kiểm tra `q % small_prime == 0` và `(2q + 1) % small_prime == 0` trước. Nếu chia hết $\implies$ loại ngay lập tức (giảm 85–90% số lần gọi Miller-Rabin).
- [ ] **`generate_safe_prime(ctx, bitsize = 512)`:**
  - Sinh ngẫu nhiên $q$ có độ dài `bitsize - 1` bit (bật bit cao nhất để đủ độ dài bit và bit thấp nhất = `1` để là số lẻ).
  - Lọc chia thử số nhỏ cho cả $q$ và $p = 2q + 1$.
  - Kiểm tra `is_prime(q)` trước $\to$ đạt mới kiểm tra `is_prime(p)`.

### 4. Test Case bắt buộc
- Test `is_prime` với các số nhỏ: `2, 3, 4, 5, 17, 23, 341` (`341 = 11 * 31` là số giả nguyên tố Fermat cơ sở 2 — Miller-Rabin phải bắt được là hợp số!).
- Đo thời gian sinh 1 Safe Prime 512-bit (mục tiêu: vài giây đến vài chục giây, không được treo hàng giờ).

---

## Chặng 4: CSPRNG (`fips202`) & Sinh Khóa Bí Mật

### 1. Đối chiếu giáo trình & tài liệu
- `TÀI LIỆU MÃ HÓA MẬT MÃ.pdf` — **Giao thức DH (tr. 52: bước chọn ngẫu nhiên $x, y \in \mathbb{Z}_p$)**.
- `prng_sample/lib/fips202/` (`prng_seed`, `prng_next_u64`).

### 2. Danh sách việc cần code
- [ ] **Hàm sinh `uint512_t` ngẫu nhiên từ `prng_ctx`:** Ghép 8 lần gọi `prng_next_u64(ctx)` vào `digits[0..7]`.
- [ ] **Hàm sinh `uint512_t` đúng số bit (`bitsize`):** Dùng mask bit để cắt đúng độ dài `bitsize` (ví dụ 511-bit cho $q$, 512-bit cho số lớn) và ép bit `bitsize - 1` thành `1`.
- [ ] **`generate_private_key(ctx, p)`:** Sinh số ngẫu nhiên $r$, đưa vào khoảng $[2, p - 2]$ bằng công thức:
  $$a = (r \bmod (p - 3)) + 2$$

---

## Chặng 5: Giao Thức Diffie-Hellman, Benchmark & Báo Cáo

### 1. Đối chiếu giáo trình & tài liệu
- `TÀI LIỆU MÃ HÓA MẬT MÃ.pdf` — **Chương 2: Hệ mã công khai Diffie-Hellman (tr. 52–57)**.
- `Lab01.pdf` — Mục 2.4 & 2.5 (tr. 3) và Mục 3 (tr. 4).

### 2. Danh sách việc cần code & hoàn thiện
- [ ] **Luồng `main()` chuẩn DH (theo `Lab01.pdf` tr. 2 & giáo trình tr. 52–53):**
  1. Khởi tạo `prng_ctx` từ `randombytes`.
  2. Sinh Safe Prime $p$ (512-bit, có thể cấu hình `bit_size`), chọn $g = 2$ (và kiểm chứng phần tử sinh theo tiêu chí tr. 57).
  3. Sinh khóa riêng $a$ (Alice), $b$ (Bob) $\in [2, p - 2]$.
  4. Tính khóa công khai $A = \text{ExpMod}(g, a, p)$ và $B = \text{ExpMod}(g, b, p)$.
  5. Tính bí mật chung $s_A = \text{ExpMod}(B, a, p)$ và $s_B = \text{ExpMod}(A, b, p)$.
  6. In kết quả dạng Hex và kiểm chứng `s_A == s_B`.
- [ ] **Benchmark & Kiểm thử chéo:**
  - Đo thời gian chạy từng chặng (sinh Safe Prime, tính `ExpMod`, toàn bộ giao thức).
  - Kiểm tra biên dịch sạch trên Linux (`Makefile` với `-std=c++14`, bỏ `-lntl -lgf2x -lgmp`).
- [ ] **Hoàn thiện Báo cáo PDF & Đóng gói nộp bài:**
  - Đủ 6 mục theo `Lab01.pdf` (tr. 3), đối chiếu công thức giáo trình và kết quả benchmark thực tế.
  - Đóng gói đúng chuẩn `<24127252-24127260>.zip` gồm `project_01_source` (không kèm file `.bat`/`.exe`) và `project_01_report`.
