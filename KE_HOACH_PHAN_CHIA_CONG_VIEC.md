# KẾ HOẠCH LÀM VIỆC & MA TRẬN DÒ LỖI ĐỒ ÁN 1: DIFFIE-HELLMAN KEY EXCHANGE
**Môn học:** Nhập môn Mã hóa Mật mã  
**Học kỳ:** 2026 - 2027  
**Quy cách nộp bài:** `<24127252-24127260>.zip`  
- Thư mục mã nguồn: `project_01_source` (C++14 trở xuống, có `Makefile`, `README.md`)
- Thư mục báo cáo: `project_01_report` (chứa file `24127252-24127260_Report.pdf`)

---

## 🎯 CHIẾN LƯỢC MỚI: PHÁT TRIỂN SONG SONG ĐỘC LẬP & TỔNG HỢP CHÉO
> **Phương châm:** *"Song mã độc lập – Đối chiếu thực nghiệm – Hợp lưu tinh hoa"*
> 
> Thay vì chia đôi mỗi người một nửa dễ dẫn tới tình trạng "hổng kiến thức phần của bạn", **cả hai thành viên (Nguyễn Khánh Toàn và Phạm Nguyễn Thanh Tùng) đều tự mình làm trọn vẹn 100% đồ án** từ BigInt đến Diffie-Hellman và phác thảo báo cáo.  
> Đúng **15/11/2026**, hai bạn sẽ ngồi lại cùng Mentor: đối chiếu code, benchmark tốc độ, rà soát ma trận lỗi và chọn lọc những đoạn mã tối ưu nhất để hợp nhất thành một bản nộp duy nhất đạt điểm tuyệt đối.

### 👥 THÀNH VIÊN THỰC HIỆN
| STT | Họ và Tên | MSSV | Vai trò trong giai đoạn độc lập (10/11 - 14/11) | Vai trò trong giai đoạn tổng hợp (15/11) |
| :---: | :--- | :---: | :--- | :--- |
| **1** | **Nguyễn Khánh Toàn** | **24127252** | Cài đặt toàn bộ 5 chặng (Track A) + Viết nháp Mục 1, 3, 6.1 | Trưởng nhóm kỹ thuật BigInt & CSPRNG, đồng tổng hợp mã nguồn & benchmark |
| **2** | **Phạm Nguyễn Thanh Tùng** | **24127260** | Cài đặt toàn bộ 5 chặng (Track B) + Viết nháp Mục 2, 4, 5, 6.2 | Trưởng nhóm thuật toán Mật mã & Giao thức DH, biên tập chính Báo cáo PDF |

---

## 📅 LỊCH TRÌNH CHI TIẾT (DEADLINE TỔNG HỢP: 15/11/2026)

```text
GIAI ĐOẠN 1: THỰC THI ĐỘC LẬP (10/11 - 14/11/2026)
├── 10/11 - 11/11: Hoàn thành BigInt uint512_t (+, -, ==, <, >, <<, >>, in Hex/Dec)
│                  và bộ phép toán modulo cơ bản (mod, AddMod).
├── 12/11:         Hoàn thiện MultMod, ExpMod (Square-and-Multiply) và tích hợp CSPRNG (fips202).
├── 13/11:         Cài đặt Miller-Rabin test (k >= 40) + Tối ưu hóa Sàng số nguyên tố nhỏ (Pre-filter)
│                  + Hàm generate_safe_prime(512).
└── 14/11:         Hoàn thiện giao thức Diffie-Hellman trong main() (Alice - Bob tính chung Secret)
                   + Viết phần báo cáo được giao phụ trách.

GIAI ĐOẠN 2: DEADLINE TỔNG HỢP & CROSS-REVIEW (15/11/2026)
├── 08:00 - 11:30: [HỌP TỔNG HỢP] So sánh 2 bản code của Toàn và Tùng:
│                  - Chạy đối chiếu kết quả từng hàm qua Ma trận dò lỗi (Verification Matrix).
│                  - Benchmark thời gian sinh Safe Prime (so sánh cách tối ưu của ai nhanh hơn).
│                  - Chọn lọc cấu trúc code sạch nhất, gom vào thư mục project_01_source.
├── 13:30 - 17:00: [HỢP NHẤT BÁO CÁO] Ghép nối các phần báo cáo:
│                  - Mục 1: Hệ thống số lớn uint512_t.
│                  - Mục 2: Cơ sở lý thuyết kiểm tra nguyên tố & Miller-Rabin.
│                  - Mục 3: Điểm cộng CSPRNG vs PRNG (FIPS 202 Keccak/SHAKE).
│                  - Mục 4: Giao thức Diffie-Hellman & Ứng dụng thực tế (TLS 1.3 / Signal).
│                  - Mục 5: Hướng dẫn biên dịch (Makefile) và điều chỉnh bit_size.
│                  - Mục 6: Tự đánh giá hiệu năng & hướng cải tiến (Karatsuba, Montgomery).
└── 19:00 - 21:00: [KIỂM DUYỆT CUỐI CÙNG] Rà soát chuẩn C++14, xuất PDF, đóng gói ZIP <24127252-24127260>.zip.
```

---

## 🔍 MA TRẬN DÒ LỖI CỐT TỬ (CRITICAL VERIFICATION MATRIX)
> **Tất cả các mục dưới đây là "Checklist sống còn". Khi hai bạn đối chiếu code vào ngày 15/11/2026, PHẢI kiểm tra từng mục và đánh dấu tick `[x]` để đảm bảo chương trình không chứa lỗi ngầm!**

### 1. Dò lỗi Lớp Số Lớn `uint512_t`
- [ ] **Thứ tự từ (Endianness):** Đã quy ước nhất quán Little-Endian chưa? (`digits[0]` là 64-bit thấp nhất LSW, `digits[7]` là 64-bit cao nhất MSW).
- [ ] **Xử lý cờ nhớ (Carry) trong phép cộng `+`:**
  - [ ] Test case cực hạn: `A = 0xFFFFFFFFFFFFFFFF...` cộng `B = 1`. Cờ nhớ có lan truyền đúng qua cả 8 word không?
  - [ ] Test case tràn: Nếu cộng làm tràn bit thứ 512, hàm có xử lý an toàn không hay gây UB (Undefined Behavior)?
- [ ] **Xử lý cờ mượn (Borrow) trong phép trừ `-`:**
  - [ ] Có bẫy kiểm tra điều kiện tiên quyết $A \ge B$ trước khi trừ không? Nếu $A < B$ thì xử lý thế nào để không bị vòng lặp underflow?
- [ ] **Toán tử so sánh (`<`, `>`, `==`, `<=`, `>=`):**
  - [ ] Phép so sánh bắt buộc duyệt từ `digits[7]` ngược về `digits[0]`. Đã kiểm tra trường hợp $A == B$ thì `<` và `>` đều trả về `false` chưa?
- [ ] **Dịch bit trái/phải (`<<`, `>>`):**
  - [ ] Dịch 1 bit (`rem << 1`): Bit 63 của `digits[i]` có được chuyển sang bit 0 của `digits[i+1]` không?
  - [ ] Trích xuất bit thứ $i$ ($i \in [0, 511]$): Hàm lấy bit `get_bit(i)` có đúng vị trí `digits[i / 64] & (1ULL << (i % 64))` không?
- [ ] **Hàm xuất chuỗi (Hex/Dec String):**
  - [ ] Khi in chuỗi Hex, các số 0 ở đầu (leading zeros) trong từng word có được đệm `std::setw(16)` và `std::setfill('0')` không? (Nếu không đệm 0, giá trị in ra sẽ bị méo mó hoàn toàn).

---

### 2. Dò lỗi Bộ Phép Toán Modulo Chống Tràn (Pseudocode Thầy Cho)
- [ ] **Hàm chia dư nhị phân `mod(x, y)`:**
  - [ ] Duyệt từ bit cao nhất $n-1$ về bit 0 của $x$.
  - [ ] Mỗi bước: `rem = (rem << 1) + bit_i`. Kiểm tra `if (rem >= y) rem = rem - y`.
  - [ ] Đã kiểm tra trường hợp chia cho 0 ($y == 0$) hoặc số bị chia nhỏ hơn số chia ($x < y \implies \text{return } x$) chưa?
- [ ] **Hàm cộng mô-đun `AddMod(x, y, p)`:**
  - [ ] **Bẫy nguy hiểm nhất:** Tuyệt đối KHÔNG viết `if (x + y >= p)` vì $x + y$ có thể tràn bit 512!
  - [ ] Đã viết đúng theo mã giả: `if (x >= p - y) return x - (p - y); else return x + y;` chưa?
  - [ ] Đã đảm bảo đầu vào $x < p$ và $y < p$ bằng cách lấy `x = x % p; y = y % p;` ngay dòng đầu chưa?
- [ ] **Hàm nhân mô-đun `MultMod(x, y, p)`:**
  - [ ] Dùng thuật toán Binary Add-and-Shift: duyệt từng bit $y_i$ từ 0 đến $n-1$.
  - [ ] Nếu $y_i == 1 \implies$ `ret = AddMod(ret, x, p)`.
  - [ ] Sau đó nhân đôi: `x = AddMod(x, x, p)`.
  - [ ] **Kiểm tra:** Đã test với trường hợp $y = 0$ (kết quả phải bằng 0), $y = 1$ (kết quả bằng $x \pmod p$) chưa?
- [ ] **Hàm lũy thừa mô-đun `ExpMod(x, y, p)` (Square-and-Multiply):**
  - [ ] Khởi tạo `ret = 1; base = x % p;`.
  - [ ] Duyệt từng bit của $y$ từ bit 0 đến bit cao nhất của $y$:
    - Nếu bit bật: `ret = MultMod(ret, base, p)`.
    - Bình phương: `base = MultMod(base, base, p)`.
  - [ ] Trường hợp $y = 0$: Kết quả phải ra $1 \pmod p$ (nếu $p > 1$).

---

### 3. Dò lỗi Thuật Toán Kiểm Tra Số Nguyên Tố Miller-Rabin
- [ ] **Kiểm tra tính chẵn lẻ & trường hợp biên nhỏ:**
  - [ ] Đã kiểm tra $p < 2 \implies$ không nguyên tố?
  - [ ] $p == 2$ hoặc $p == 3 \implies$ nguyên tố?
  - [ ] $p \% 2 == 0 \implies$ hợp số?
- [ ] **Phân rã $p - 1 = 2^r \cdot m$ ($m$ lẻ):**
  - [ ] Đã trừ $1$ trên số lớn: $t = p - 1$.
  - [ ] Đếm số lần dịch phải cho đến khi bit thấp nhất của $t$ là 1: tìm được $r$ và số lẻ $m$.
- [ ] **Vòng lặp kiểm tra với cơ sở ngẫu nhiên $a$:**
  - [ ] Cơ sở $a$ có được sinh ngẫu nhiên thỏa $a \in [2, p - 2]$ chưa?
  - [ ] Tính $x = ExpMod(a, m, p)$.
  - [ ] Nếu $x == 1$ hoặc $x == p - 1 \implies$ vượt qua vòng này, tiếp tục vòng lặp cơ sở mới.
  - [ ] Lặp lại tối đa $r - 1$ lần: $x = ExpMod(x, 2, p)$ (hoặc `MultMod(x, x, p)`):
    - Nếu $x == p - 1 \implies$ vượt qua vòng này, break sang cơ sở tiếp theo.
    - Nếu $x == 1 \implies$ **chắc chắn là hợp số!**
  - [ ] Nếu hết $r - 1$ lần bình phương mà không gặp $p - 1 \implies$ **chắc chắn là hợp số!**
- [ ] **Số vòng lặp kiểm tra $k$:**
  - [ ] Đã thiết lập $k \ge 40$ (xác suất sai số $< 4^{-40} \approx 2^{-80}$) chưa?

---

### 4. Dò lỗi Tối Ưu Hóa Sinh Số Nguyên Tố An Toàn (`generate_safe_prime`)
- [ ] **Định nghĩa Safe Prime:** $p$ nguyên tố và $q = \frac{p-1}{2}$ cũng là số nguyên tố ($p = 2q + 1$).
- [ ] **Bẫy treo máy (Performance Trap):**
  - [ ] **NGUY HIỂM:** Nếu sinh số 512-bit ngẫu nhiên rồi ném thẳng vào hàm Miller-Rabin, chương trình sẽ chạy mất 30 phút - vài tiếng mới ra một Safe Prime!
  - [ ] **GIẢI PHÁP BẮT BUỘC ĐÃ CÀI ĐẶT CHƯA:**
    1. Tạo một danh sách khoảng 100 đến 300 số nguyên tố nhỏ đầu tiên: `primes = {3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, ...}`.
    2. Sinh ngẫu nhiên số lẻ $q$ (đảm bảo set bit 0 = 1 và bit cao nhất 511 = 1 để đủ 512-bit).
    3. Tính $p = 2q + 1$.
    4. Sàng thử (Trial Division): Lấy $q \pmod{\text{prime\_small}}$ và $p \pmod{\text{prime\_small}}$. Nếu chia hết $\implies$ bỏ ngay lập tức, sinh số khác!
    5. Chỉ khi vượt qua toàn bộ sàng số nguyên tố nhỏ mới chạy Miller-Rabin cho $q$.
    6. Nếu $q$ đỗ Miller-Rabin $\implies$ mới chạy tiếp Miller-Rabin cho $p$.
  - [ ] **Đo lường thời gian:** Thời gian sinh Safe Prime 512-bit có hoàn thành trong khoảng vài giây đến dưới 1 phút không?

---

### 5. Dò lỗi Bộ Sinh Số Ngẫu Nhiên Mật Mã (CSPRNG) & Khóa Riêng
- [ ] **Entropy Seed:**
  - [ ] Đã lấy seed ngẫu nhiên từ hệ thống chưa (ví dụ: `std::random_device`, thời gian thực nano-second từ `std::chrono::high_resolution_clock`)?
  - [ ] Tránh dùng `srand(time(NULL))` vì chỉ có độ phân giải 1 giây, dễ bị đoán trước.
- [ ] **XOF (SHAKE/Keccak từ `lib/fips202`):**
  - [ ] Đã gọi đúng hàm băm XOF để trích xuất đủ $512 \text{ bit} = 64 \text{ bytes}$ vào mảng `digits[8]` chưa?
- [ ] **Hàm `generate_private_key(p)`:**
  - [ ] Đã đảm bảo khóa riêng $a$ nằm nghiêm ngặt trong đoạn $[2, p - 2]$ chưa?
  - [ ] Công thức chuẩn: $a = (a \pmod{p - 3}) + 2$.

---

### 6. Dò lỗi Giao Thức Trao Đổi Khóa Diffie-Hellman & Tích Hợp `main()`
- [ ] **Tham số công khai:**
  - [ ] $p$ là số nguyên tố an toàn 512-bit được sinh ra.
  - [ ] Phần tử sinh $g = 2$ (hoặc giá trị $g$ phù hợp với nhóm con).
- [ ] **Các bước trao đổi:**
  - [ ] Alice sinh $a$, tính $A = ExpMod(g, a, p)$.
  - [ ] Bob sinh $b$, tính $B = ExpMod(g, b, p)$.
  - [ ] Alice nhận $B$, tính $s_A = ExpMod(B, a, p)$.
  - [ ] Bob nhận $A$, tính $s_B = ExpMod(A, b, p)$.
- [ ] **Kiểm chứng tính đúng đắn:**
  - [ ] Đã kiểm tra $s_A == s_B$ chưa?
  - [ ] Đã in ra chuỗi Hex của $s_A$ và $s_B$ để chứng minh bằng mắt thường là hai chuỗi 512-bit hoàn toàn trùng khớp từng ký tự chưa?
  - [ ] Có xuất dòng xác nhận: `Quá trình tính toán đúng không? 1` (hoặc `true`) theo đúng mẫu đề bài không?

---

## ❓ BỘ CÂU HỎI PHẢN BIỆN FIRST-PRINCIPLES (SOCRATIC QUESTIONS)
> *Bộ câu hỏi này do Thầy (Mentor) đặt ra. Vào ngày 15/11/2026, hai bạn Toàn và Tùng phải vấn đáp chéo nhau các câu hỏi này. Nếu trả lời trôi chảy, nhóm sẽ tự tin đạt điểm tối đa khi thầy cô hỏi vấn đáp!*

1. **Về Biểu Diễn Số Lớn:**
   - *Câu hỏi:* Tại sao máy tính của chúng ta là kiến trúc 64-bit nhưng lại không thể tính trực tiếp $g^a \pmod p$ với số 512-bit? Cấu trúc `digits[8]` lưu trữ trọng số của các bit như thế nào?
   - *Câu hỏi:* Khi cộng hai từ 64-bit `a + b`, làm sao nhận biết được trong C++ phép cộng đó đã bị tràn (Overflow)? Tại sao việc ép kiểu lên `__uint128_t` lại giúp giải quyết triệt để vấn đề này?

2. **Về Bản Chất Thuật Toán Modulo Của Thầy:**
   - *Câu hỏi:* Trong hàm `AddMod(x, y, p)`, tại sao phép kiểm tra `x >= p - y` lại tương đương với $x + y \ge p$? Tại sao ta không được cộng $x + y$ trước rồi mới so sánh với $p$?
   - *Câu hỏi:* Thuật toán `MultMod(x, y, p)` hoạt động theo nguyên lý gì? Tại sao ta không cần một kiểu dữ liệu `uint1024_t` mà vẫn có thể nhân được hai số 512-bit modulo $p$?
   - *Câu hỏi:* Độ phức tạp tính toán (theo số phép toán bit) của `ExpMod` là bao nhiêu? Tại sao phương pháp Square-and-Multiply lại giảm số phép nhân từ $O(p)$ xuống $O(\log p)$?

3. **Về Số Nguyên Tố & Thuật Toán Miller-Rabin:**
   - *Câu hỏi:* Định lý Fermat nhỏ phát biểu gì? Tại sao kiểm tra Fermat nhỏ ($a^{p-1} \equiv 1 \pmod p$) lại không đủ tin cậy để khẳng định $p$ là số nguyên tố? (Khái niệm số giả nguyên tố Carmichael là gì?).
   - *Câu hỏi:* Thuật toán Miller-Rabin khắc phục điểm yếu của Fermat nhỏ bằng bổ đề nào về căn bậc hai của 1 modulo số nguyên tố ($x^2 \equiv 1 \pmod p$)?
   - *Câu hỏi:* Tại sao ta chọn số vòng lặp $k = 40$? Xác suất một hợp số lọt qua $k$ vòng thử là bao nhiêu?

4. **Về Mật Mã Học & An Toàn Diffie-Hellman:**
   - *Câu hỏi:* Tại sao trong Diffie-Hellman ta bắt buộc phải dùng **Safe Prime** $p = 2q + 1$ mà không dùng số nguyên tố ngẫu nhiên bất kỳ? Nếu dùng số nguyên tố thường có $p-1$ là tích của nhiều số nguyên tố nhỏ (smooth number) thì kẻ tấn công sẽ dùng thuật toán gì để bẻ khóa (gợi ý: thuật toán Pohlig-Hellman)?
   - *Câu hỏi:* Bài toán Logarit Rời Rạc (DLP) là gì? Khác biệt cơ bản giữa Computational Diffie-Hellman (CDH) và Decisional Diffie-Hellman (DDH) là gì?
   - *Câu hỏi:* Tại sao giao thức Diffie-Hellman cổ điển dễ bị tấn công Kẻ đứng giữa (Man-in-the-Middle)? Trong thực tế (như TLS 1.3), người ta kết hợp thêm giải pháp gì để chống lại kiểu tấn công này?

5. **Về Tính Ngẫu Nhiên (CSPRNG - Điểm cộng):**
   - *Câu hỏi:* Tại sao hàm `rand()` có sẵn trong thư viện `<cstdlib>` lại bị nghiêm cấm trong các ứng dụng an toàn mật mã?
   - *Câu hỏi:* Thuộc tính "Next-bit Unpredictability" của CSPRNG nghĩa là gì? Thư viện Keccak/SHAKE (FIPS 202) hoạt động theo mô hình bọt biển (Sponge Construction) như thế nào?

---

## 📦 QUY CHUẨN ĐÓNG GÓI & NỘP BÀI CUỐI CÙNG

```text
24127252-24127260.zip
├── project_01_source/
│   ├── Makefile                # Lệnh 'make' biên dịch ra file thực thi dh_test
│   ├── README.md                # Hướng dẫn chạy chương trình & cấu hình số bit
│   ├── main.cpp                 # Luồng chính Diffie-Hellman theo Lab01.pdf
│   ├── u512.h / u512.cpp        # Lõi BigInt & các phép toán Modulo không tràn
│   ├── dh.h / dh.cpp            # Miller-Rabin, Safe Prime, Khóa riêng & DH
│   └── lib/
│       └── fips202/             # Thư viện mẫu CSPRNG Keccak/SHAKE
└── project_01_report/
    └── 24127252-24127260_Report.pdf  # Báo cáo chuẩn cấu trúc 6 mục của Bộ môn
```

> ⚠️ **Quy tắc vàng trước khi nộp (Check vào tối 15/11/2026):**
> 1. Thử giải nén file `.zip` ra một thư mục tạm, gõ lệnh `make clean && make` xem có sinh file thực thi không.
> 2. Chạy `./dh_test` (hoặc `dh.exe` trên Windows) xem output có in ra đầy đủ khóa bí mật chung và xác nhận trùng khớp không.
> 3. Kiểm tra cờ biên dịch trong `Makefile` đảm bảo `-std=c++14 -O3 -Wall`.
