# SỔ TAY GIẢI PHẪU CODE ĐỒ ÁN 1 — GHI CHÉP CHI TIẾT & ÔN TẬP VẤN ĐÁP

> **Mục đích:** Giải thích cặn kẽ từng cú pháp C/C++ mới lạ theo kiểu **nhập môn dễ hiểu nhất** (kèm ẩn dụ đời thường & bẫy hay gặp), từng hàm đã viết trong `u512.h`, `u512.cpp`, `dh.h`, `dh.cpp`, `main.cpp`, **ví dụ số nhỏ chạy tay từng bước**, **kịch bản thuyết minh video demo**, và **bộ 35 câu hỏi vấn đáp bắt bài giảng viên** để Nhóm 04 tự tin bảo vệ đạt điểm tối đa.
> **Đối chiếu giáo trình & báo cáo:** `TÀI LIỆU MÃ HÓA MẬT MÃ.pdf`, `pseudocode-modular-operation.pdf`, `24127252-24127260_Report.pdf`, và `LƯU Ý VẤN ĐÁP.txt`.

---

## MỤC LỤC *(Ctrl + Click để nhảy nhanh tới từng phần)*

- [**PHẦN 0: Checklist Vấn Đáp & Kịch Bản Thuyết Minh Video Demo**](#phần-0-checklist-vấn-đáp--kịch-bản-thuyết-minh-video-demo)
  - [1. Thông tin & Quy định Vấn Đáp (Nhóm 04)](#1-thông-tin--quy-định-vấn-đáp-nhóm-04)
  - [2. Kịch bản thuyết minh khi show Video Demo](#2-kịch-bản-thuyết-minh-khi-show-video-demo-nói-trực-tiếp-trong-115-phút)
- [**PHẦN 1: Từ Điển Cú Pháp C/C++ Mới Lạ (Giải Thích Kiểu Nhập Môn)**](#phần-1-từ-điển-cú-pháp-cc-mới-lạ-giải-thích-kiểu-nhập-môn)
  - [1. Kiểu số nguyên chuẩn bit & Hậu tố `ULL`](#1-kiểu-số-nguyên-chuẩn-bit--hậu-tố-ull)
  - [2. Tham chiếu hằng `const uint512_t &a` — *"Khóa cứng rồi sao tính?"*](#2-tham-chiếu-hằng-const-uint512_t-a--khóa-cứng-rồi-sao-tính)
  - [3. Nạp chồng toán tử (`operator+`, `operator<`, `operator<<`...)](#3-nạp-chồng-toán-tử-operator-operator-operator)
  - [4. Phép toán Bitwise (Thao tác trực tiếp trên từng công tắc `0`/`1`)](#4-phép-toán-bitwise-thao-tác-trực-tiếp-trên-từng-công-tắc-01)
  - [5. Ép kiểu `(uint128_t)` và `(uint64_t)`](#5-ép-kiểu-uint128_t-và-uint64_t)
  - [6. Từ khóa `static` trong `dh.cpp`](#6-từ-khóa-static-trong-dhcpp)
  - [7. Con trỏ `prng_ctx *ctx`, dấu `&ctx` và mũi tên `ctx->sponge`](#7-con-trỏ-prng_ctx-ctx-dấu-ctx-và-mũi-tên-ctx-sponge)
  - [8. Định dạng in `std::hex`, `std::setw(16)`, `std::setfill('0')`, `std::dec`](#8-định-dạng-in-stdhex-stdsetw16-stdsetfill0-stddec)
  - [9. Include Guard & Phân nhánh HĐH (`#ifdef _WIN32`)](#9-include-guard-ifndef--define--endif--phân-nhánh-hđh-ifdef-_win32)
  - [10. Đo thời gian (`std::chrono`) & Toán tử 3 ngôi (`?:`)](#10-đo-thời-gian-stdchrono--toán-tử-3-ngôi--trong-maincpp)
- [**PHẦN 2: Giải Phẫu Từng Hàm & Ví Dụ Số Nhỏ Chạy Tay**](#phần-2-giải-phẫu-từng-hàm--ví-dụ-số-nhỏ-chạy-tay)
  - [A. File `u512.h` & `u512.cpp` (Chặng 1 — Động cơ số lớn 512-bit)](#a-file-u512h--u512cpp-chặng-1--động-cơ-số-lớn-512-bit)
  - [B. File `dh.cpp` (Chặng 2, 3, 4 — Modulo, Nguyên tố & CSPRNG)](#b-file-dhcpp-chặng-2-3-4--modulo-nguyên-tố--csprng)
  - [C. File `main.cpp` (Chặng 5 — Giao thức Diffie-Hellman hoàn chỉnh)](#c-file-maincpp-chặng-5--giao-thức-diffie-hellman-hoàn-chỉnh)
  - [D. Thư viện CSPRNG có sẵn (`lib/fips202/prng.cpp`)](#d-thư-viện-csprng-có-sẵn-của-giảng-viên-libfips202prngcpp)
- [**PHẦN 3: Demo Toàn Bộ Luồng Chạy — Từ Output Màn Hình Truy Ngược Về Hàm**](#phần-3-demo-toàn-bộ-luồng-chạy--từ-output-màn-hình-truy-ngược-về-hàm)
  - [1. Output thực tế trên màn hình khi chạy chương trình](#1-output-thực-tế-trên-màn-hình-khi-chạy-chương-trình)
  - [2. Truy vết từng dòng Output → Dòng code `main.cpp` → Chuỗi hàm thực thi](#2-truy-vết-từng-dòng-output-to-dòng-code-maincpp-to-chuỗi-hàm-thực-thi)
- [**PHẦN 4: Kiến Thức Chuyên Sâu Trong Report (`24127252-24127260_Report.pdf`)**](#phần-4-kiến-thức-chuyên-sâu-trong-report-24127252-24127260_reportpdf)
  - [1. Bộ ba bài toán khó: DLP, CDH và DDH](#1-bộ-ba-bài-toán-khó-của-diffie-hellman-dlp-cdh-và-ddh-report-tr-4--tr-1011)
  - [2. Hai điều kiện của CSPRNG & Phá LCG](#2-hai-điều-kiện-của-csprng--phá-lcg-report-tr-89)
  - [3. Ứng dụng thực tế: TLS 1.3, DHE/ECDHE và PFS](#3-ứng-dụng-thực-tế-tls-13-dheecdhe-và-perfect-forward-secrecy-pfs-report-tr-11)
  - [4. Cách giải thích Bảng Benchmark thực nghiệm](#4-cách-giải-thích-bảng-benchmark-thực-nghiệm-report-tr-1213)
  - [5. Hạn chế & 3 Hướng tối ưu mở rộng](#5-hạn-chế--3-hướng-tối-ưu-mở-rộng-report-tr-14)
- [**PHẦN 5: Bộ Câu Hỏi "Tủ" Vấn Đáp & Bắt Bài Thầy (Chép Cuối Vở)**](#phần-5-bộ-câu-hỏi-tủ-vấn-đáp--bắt-bài-thầy-chép-cuối-vở)
  - [Bổ sung: Bộ câu hỏi "Bắt bài thầy" (Câu 22 – 35)](#bổ-sung-bộ-câu-hỏi-bắt-bài-thầy-hay-bị-chỉ-thẳng-vào-codedemo-để-hỏi)

---

## PHẦN 0: CHECKLIST VẤN ĐÁP & KỊCH BẢN THUYẾT MINH VIDEO DEMO

### 1. Thông tin & Quy định Vấn Đáp (Nhóm 04)
- **Thời gian:** Sáng Thứ 7, ngày **28/11/2026**, khung **9:35 – 9:45** (vào sảnh chờ Discord **trước 30 phút**, tức trước **9:05**).
- **Thành viên tham gia:** **Tất cả thành viên** (`24127252 - Nguyễn Khánh Toàn` & `24127260 - Phạm Nguyễn Thanh Tùng`).
- **Cú pháp đổi tên Discord:** `[Nhóm 04] - Họ và Tên`.
- **Tài nguyên phải mở sẵn trước khi vào phòng:**
  1. Video demo (1–2 phút) quay từ bước tải trực tiếp bài nộp trên Moodle.
  2. Thư mục source code tải trực tiếp từ Moodle + cửa sổ PowerShell mở sẵn tại `project_01_source` để chạy live nếu thầy yêu cầu.
- **Lệnh chạy nhanh trên Windows PowerShell (1 dòng duy nhất, không lỗi thiếu thư mục `bin`):**
  ```powershell
  mkdir bin -Force | Out-Null; g++ -std=c++14 -O3 -Wall -Wextra src/main.cpp src/u512.cpp src/dh.cpp lib/fips202/prng.cpp lib/fips202/fips202.c -I src -I lib/fips202 -lbcrypt -o bin/dh.exe; .\bin\dh.exe
  ```
  *(Lưu ý: Trên Linux/WSL có `make`, chỉ cần chạy `make clean && make run-dh`).*

- **Giải phẫu từng thành phần trong lệnh chạy (đề phòng thầy hỏi từng cờ):**

| Thành phần / Cờ | Ý nghĩa & Tác dụng thực tế |
| :--- | :--- |
| `mkdir bin -Force \| Out-Null` | Tạo sẵn thư mục `bin` nếu chưa có (`-Force` để không báo lỗi đỏ nếu `bin` đã tồn tại; `Out-Null` để ẩn thông báo tạo thư mục). |
| `g++` | Gọi trình biên dịch C++ của MinGW/GCC. |
| `-std=c++14` | Ép biên dịch theo đúng chuẩn **C++14** (khớp yêu cầu trong `Makefile` và dùng được `std::chrono`, `auto`, v.v.). |
| `-O3` | Bật mức **tối ưu tốc độ cao nhất** (inline hàm, tối ưu vòng lặp). Nếu bỏ `-O3`, sinh Safe Prime 512-bit sẽ chậm hơn gấp nhiều lần. |
| `-Wall -Wextra` | Bật toàn bộ cảnh báo chuẩn và cảnh báo mở rộng để phát hiện sớm lỗi tiềm ẩn (như biến chưa dùng, ép kiểu nguy hiểm). *(Trong `Makefile` còn có thêm `-Wpedantic -Wvla -Wredundant-decls` để siết chặt chuẩn C++ và cấm mảng độ dài biến thiên VLA).* |
| `src/main.cpp src/u512.cpp src/dh.cpp lib/fips202/prng.cpp lib/fips202/fips202.c` | Danh sách toàn bộ các file mã nguồn (`.cpp` và `.c`) cần biên dịch và liên kết (link) thành một chương trình duy nhất. |
| `-I src -I lib/fips202` | Chỉ đường dẫn thư mục chứa file header (`.h`) để khi code viết `#include "prng.h"` hay `#include "u512.h"` thì `g++` tìm thấy ngay (nếu thiếu `-I lib/fips202` sẽ lỗi `prng.h: No such file or directory`). |
| `-lbcrypt` | Liên kết thư viện hệ thống `bcrypt.lib` của Windows để dùng hàm `BCryptGenRandom` trong `prng.cpp` (trên Linux không cần cờ này vì dùng syscall `getrandom()`). |
| `-o bin/dh.exe` | Đặt tên và đường dẫn file thực thi đầu ra là `bin/dh.exe`. |
| `.\bin\dh.exe` | Chạy file vừa biên dịch xong ngay trong PowerShell. |

### 2. Kịch bản thuyết minh khi show Video Demo (nói trực tiếp trong 1–1.5 phút)
> Theo Q&A của thầy: *"Các bạn không cần làm phụ đề, vì các bạn sẽ giải thích trong quá trình vấn đáp (show video) luôn."*
- **Giây 0–15 (Tải từ Moodle & giải nén):** *"Dạ thưa thầy, đây là video nhóm em quay từ lúc tải trực tiếp file bài nộp `24127252-24127260.zip` từ Moodle về máy và giải nén vào thư mục `project_01_source`."*
- **Giây 15–30 (Biên dịch bằng `g++`):** *"Tiếp theo nhóm em mở PowerShell tại thư mục mã nguồn và biên dịch với chuẩn C++14, cờ tối ưu `-O3`, liên kết thư viện `fips202` và `-lbcrypt` của Windows để lấy entropy hệ điều hành."*
- **Giây 30–50 (Chạy chương trình & kết quả):** *"Chương trình thực hiện Pha 1 sinh Safe Prime $p$ 512-bit (mất khoảng 1–5 giây nhờ bộ lọc 50 số nguyên tố nhỏ loại 97,21% hợp số), chọn $g = 2$; Pha 2 sinh khóa riêng $a, b \in [2, p-2]$ bằng CSPRNG SHAKE-128 và tính khóa công khai $A, B$; Pha 3 Alice và Bob tính bí mật chung và xác minh trùng khớp 100% (`THANH CONG (TRUE)`)."*

---

## PHẦN 1: TỪ ĐIỂN CÚ PHÁP C/C++ MỚI LẠ (GIẢI THÍCH KIỂU NHẬP MÔN)

> **Dành cho người mới học C/C++:** Đừng sợ những ký hiệu nhìn hơi "dị" như `uint64_t`, `1ULL`, `const &`, `<<`, `|=`, `ctx->sponge`. Bản chất chúng chỉ là vài quy ước rất đơn giản để nói chuyện với bộ nhớ máy tính.

### 1. Kiểu số nguyên chuẩn bit & Hậu tố `ULL`
- **Tại sao không dùng `int` hay `long` cho khỏe?** Vì `int` truyền thống chỉ chứa được tối đa khoảng $\pm 2$ tỷ ($2^{31}-1$) và kích thước của `long` có thể đổi tùy máy Windows/Linux. Trong mật mã, sai 1 bit là sai toàn bộ bài toán!
- `uint8_t`, `uint16_t`, `uint32_t`, `uint64_t`: Chữ **`u`** là *unsigned* (chỉ chứa số dương từ $0$ trở lên), **`int`** là số nguyên, con số ở giữa là **độ rộng cố định** đúng 8 / 16 / 32 / 64 bit.
- `uint128_t` (được định nghĩa bằng `#define uint128_t __uint128_t` trong `u512.h`): Kiểu mở rộng 128-bit của trình biên dịch GCC/Clang trên CPU 64-bit. Dùng làm "bình chứa tạm" khi cộng/trừ 2 số 64-bit để không bị tràn mất bit nhớ. *(C++ không có sẵn kiểu 128-bit chuẩn, nên ta mượn `__uint128_t` của GCC).*
- `size_t`: Kiểu số nguyên không dấu chuyên dùng cho chỉ số mảng (`i = 0..7`) và kích thước (`bitsize = 512`).
- **`1ULL` nghĩa là gì?**
  - Viết tắt của `Unsigned Long Long` (số `1` được ép có đủ **64 bit**: `000...0001`).
  - **Cạm bẫy chết người nếu thiếu `ULL`:** Số `1` bình thường trong C++ mặc định chỉ rộng **32 bit**! Nếu viết `1 << 40`, bạn đang đẩy số `1` vượt quá biên 32 bit $\to$ gây lỗi **Undefined Behavior (UB)** (kết quả rác hoặc sai bét). Còn viết `1ULL << 40` thì số `1` rộng tới 64 bit nên dịch từ `0` đến `63` an toàn tuyệt đối.

### 2. Tham chiếu hằng `const uint512_t &a` — *"Khóa cứng rồi sao tính?"*
Đây là thắc mắc phổ biến nhất của người mới học C++: **Nếu tham số ghi `const` là khóa cứng không cho sửa, vậy hàm lấy gì để tính?**
- **Câu trả lời ngắn gọn:** `const` chỉ **khóa quyền sửa đầu vào (`a`, `b`)**, còn kết quả phép tính được **ghi vào một biến mới hoàn toàn** (như biến `res` không có `const`) rồi `return` ra ngoài!
  ```cpp
  uint512_t operator+(const uint512_t &a, const uint512_t &b)
  {
      uint512_t res; // Biến mới tinh, KHÔNG có const -> sửa thoải mái!
      ...
      res.digits[i] = (uint64_t)sum; // Chỉ ĐỌC a, b rồi GHI vào res
      return res;
  }
  ```
- **Tại sao lại cần `const` và `&` đi chung với nhau?**
  - Một biến `uint512_t` nặng `8 × 8 = 64 bytes`. Nếu viết `operator+(uint512_t a, uint512_t b)` (không có `&`), mỗi lần gọi hàm máy tính phải **photo copy** toàn bộ 64 bytes của `a` và `b` (rất chậm khi chạy hàng triệu vòng lặp!).
  - Dấu `&` (**tham chiếu**): Cho hàm nhìn thẳng vào biến gốc ngoài `main()`, không cần copy 64 bytes.
  - Từ khóa `const` (**hằng**): Vì `&` cho phép nhìn thẳng vào biến gốc, thêm `const` để cam kết hàm chỉ **đọc** chứ không được phép sửa làm hỏng `a`, `b` của người gọi (khi viết `c = a + b`, bạn đâu muốn `a` và `b` bị biến dạng!).
  - **Lợi ích bí mật của `const &`:** Cho phép nối các phép tính tạm như `(a + b) + c`. Nếu bỏ `const` mà chỉ để `uint512_t &a`, C++ sẽ báo lỗi biên dịch ngay vì `(a + b)` là kết quả tạm, không cho phép sửa trực tiếp.
  - **So sánh ngược lại:** Nhìn hàm `void set_bit(uint512_t &a, int i)` trong `u512.cpp` — hàm này **cố tình bỏ `const`** vì mục đích của nó là bật trực tiếp bit thứ `i` trên chính biến `a` truyền vào!
  - *Ẩn dụ:* Vào thư viện đọc sách tại chỗ (`&`) và bị cấm lấy bút viết đè lên sách (`const`), muốn ghi chú thì lấy tờ giấy nháp riêng (`res`) ra viết!

### 3. Nạp chồng toán tử (`operator+`, `operator<`, `operator<<`...)
- Bình thường C++ chỉ biết cộng 2 số `int` (`3 + 5`), không biết cộng 2 `struct uint512_t` (vì `struct` là kiểu do ta tự chế ra).
- Khi ta viết hàm có tên đặc biệt `uint512_t operator+(const uint512_t &a, const uint512_t &b)`, ta đang dạy C++: *"Hễ thấy dấu `+` nằm giữa hai biến `uint512_t` thì hãy tự động gọi hàm này!"*
- Nhờ đó trong code sau này ta viết `a + b`, `a < b`, `rem << 1` tự nhiên y như số nguyên thường thay vì phải gọi `cong(a, b)`, `nho_hon(a, b)` rất rối mắt.

### 4. Phép toán Bitwise (Thao tác trực tiếp trên từng công tắc `0`/`1`)
Hãy tưởng tượng một số trong máy tính là **một hàng 64 công tắc đèn** (bật = `1`, tắt = `0`). Phép toán bitwise cho phép bật/tắt/dịch từng công tắc cực nhanh:

| Toán tử | Tên gọi | Tác dụng thực tế | Ví dụ trên 4 bit (`a = 1010`, `b = 1100`) |
| :---: | :--- | :--- | :--- |
| `&` | AND | Cả 2 cùng `1` mới ra `1` (dùng để **lọc/kiểm tra bit**) | `1010 & 1100 = 1000` |
| `\|` | OR | Chỉ cần 1 trong 2 là `1` thì ra `1` (dùng để **bật/ghép bit**) | `1010 \| 1100 = 1110` |
| `~` | NOT | Lật ngược hết `0 <-> 1` (tất cả 64 bit) | `~1010 = 0101` |
| `<< k` | Dịch trái | Đẩy toàn bộ bit sang trái `k` ô, nhét `0` bên phải (**nhân $2^k$**) | `0101 << 1 = 1010` ($5 \to 10$) |
| `>> k` | Dịch phải | Đẩy toàn bộ bit sang phải `k` ô, vứt bit rơi bên phải (**chia $2^k$**) | `0101 >> 1 = 0010` ($5 \to 2$) |
| `\|=` | OR gán | `x \|= y` là viết tắt của `x = x \| y` (dùng để **bật** bit) | — |
| `&=` | AND gán | `x &= y` là viết tắt của `x = x & y` (dùng để **tắt** bit) | — |

**4 công thức Bitwise "bỏ túi" dùng khắp đồ án:**
1. **Kiểm tra số lẻ:** `(x & 1ULL) == 1ULL` — Số nhị phân chỉ lẻ khi bit tận cùng bên phải bằng `1`. Phép `& 1ULL` xóa sạch 63 bit đầu về `0`, chỉ giữ lại đúng công tắc cuối cùng để kiểm tra!
2. **Đọc bit thứ `k`:** `(val >> k) & 1ULL` — Kéo bit thứ `k` trượt về sát lề phải (vị trí `0`), rồi dùng `& 1ULL` lọc lấy đúng giá trị `0` hoặc `1` của nó.
3. **Bật bit thứ `k` lên `1`:** `val |= (1ULL << k)` — Tạo mặt nạ có đúng công tắc `k` bật `1` (các ô khác `0`), rồi đè `|` lên để bật đúng công tắc `k` mà không đụng chạm các bit khác.
4. **Tắt bit thứ `k` về `0`:** `val &= ~(1ULL << k)` — Tạo mặt nạ có đúng công tắc `k` là `0`, 63 bit còn lại toàn `1`, rồi lọc `&` để tắt riêng công tắc `k`.

### 5. Ép kiểu `(uint128_t)` và `(uint64_t)`
- **Hiểu nôm na:** C++ giống như rót nước — nếu cộng 2 ly đầy 64ml trong cái ca chỉ chứa được 64ml, nước sẽ tràn ra ngoài mất sạch!
- `(uint128_t)a.digits[i] + b.digits[i]`: Ép `a.digits[i]` sang cái ca rộng 128 bit **trước khi cộng**, để máy tính tự nâng cấp phép cộng lên chế độ 128 bit (không bị mất bit nhớ thứ 64).
- `(uint64_t)sum`: Cắt chặt lấy đúng **64 bit thấp** của thùng 128 bit (bỏ phần tràn phía trên, vì phần tràn đã đẩy qua `carry = sum >> 64` rồi).

### 6. Từ khóa `static` trong `dh.cpp`
- Đứng trước **tên hàm** (`static uint64_t mod_small(...)`): Biến hàm thành "hàng nội bộ", chỉ được gọi bên trong file `dh.cpp`, giấu khỏi các file khác để tránh đụng tên.
- Đứng trước **mảng hằng trong hàm** (`static const uint64_t small_primes[]`): Mảng 50 số nguyên tố nhỏ chỉ được tạo **1 lần duy nhất** trong RAM suốt đời chương trình, không phải tốn công tạo lại mỗi lần gọi `generate_safe_prime`.

### 7. Con trỏ `prng_ctx *ctx`, dấu `&ctx` và mũi tên `ctx->sponge`
- Trong `main.cpp`: Ta khai báo `prng_ctx ctx;` (hiểu như một cái hộp chứa trạng thái hiện tại của máy quay số Keccak).
- Khi gọi hàm: Ta truyền **`&ctx`** (*địa chỉ nhà* của cái hộp đó) vào tham số **`prng_ctx *ctx`** (*con trỏ* giữ địa chỉ cái hộp).
- **Tại sao không dùng `const &` như `uint512_t`?** Vì mỗi lần rút 1 số ngẫu nhiên, hàm **bắt buộc phải xoay đổi trạng thái bên trong** `ctx` để lần sau rút ra số khác hoàn toàn! Nếu khóa `const`, máy quay số sẽ bị kẹt cứng, lần nào cũng ra cùng một số!
- **Mẹo nhớ nhanh dấu `.` vs `->`:** Biến thường thì dùng dấu chấm (`g.digits[0]`), còn con trỏ (có dấu `*`) thì dùng mũi tên (`ctx->sponge`, thực chất là viết gọn của `(*ctx).sponge`).

### 8. Định dạng in `std::hex`, `std::setw(16)`, `std::setfill('0')`, `std::dec`
- `std::hex`: Bật công tắc cho `std::cout` chuyển sang in hệ thập lục phân (`0..9, a..f`).
- `std::setw(16)` + `std::setfill('0')`: Ép mỗi lần in phải đủ **16 ký tự** (vì 64 bit = 16 ký tự Hex, mỗi ký tự Hex = 4 bit); nếu thiếu thì lấp số `0` vào bên trái.
- `std::dec`: Tắt chế độ Hex, trả `std::cout` về hệ thập phân bình thường. **Nếu quên dòng này**, mọi số `cout` phía sau (như thời gian chạy `ms`) sẽ bị in nhầm thành chữ Hex!

### 9. Include Guard (`#ifndef ... #define ... #endif`) & Phân nhánh HĐH (`#ifdef _WIN32`)
- `#ifndef U512_H ... #define U512_H ... #endif`: Giống "khóa chống đúp" — nếu cả `main.cpp` và `dh.cpp` cùng `#include "u512.h"`, trình biên dịch chỉ đọc nội dung file đó đúng 1 lần, tránh lỗi báo khai báo trùng `struct uint512_t`.
- `#ifdef _WIN32 ... #else ... #endif`: Công tắc tự nhận diện hệ điều hành lúc biên dịch — trên Windows thì biên dịch đoạn gọi `BCryptGenRandom`, trên Linux/macOS thì biên dịch đoạn gọi `getrandom()`.

### 10. Đo thời gian (`std::chrono`) & Toán tử 3 ngôi (`?:`) trong `main.cpp`
- `auto t1 = std::chrono::high_resolution_clock::now();`: Từ khóa `auto` để C++ tự đoán kiểu dữ liệu thời điểm cực dài của `chrono` (đỡ phải gõ `std::chrono::time_point<...>`).
- `std::chrono::duration<double, std::milli>(t2 - t1).count()`: Lấy mốc sau trừ mốc trước (`t2 - t1`) rồi quy đổi sang số thực đơn vị mili-giây (`ms`).
- `(dieu_kien ? gia_tri_dung : gia_tri_sai)`: Viết tắt gọn của `if ... else ...` ngay bên trong câu lệnh `cout` (ví dụ: đúng thì in `"THANH CONG (TRUE)"`, sai thì in `"THAT BAI (FALSE)"`).

---

## PHẦN 2: GIẢI PHẪU TỪNG HÀM & VÍ DỤ SỐ NHỎ CHẠY TAY

### A. File [`u512.h`](project_01_source/src/u512.h) & [`u512.cpp`](project_01_source/src/u512.cpp) (Chặng 1 — Động cơ số lớn 512-bit)

> **Định nghĩa nền tảng trước khi đọc code:**
> - **`struct` là gì?** Là kiểu dữ liệu do lập trình viên tự thiết kế để gom nhiều biến lại thành 1 gói (ở đây `uint512_t` gom 8 biến `uint64_t` lại thành 1 số 512-bit).
> - **Word (Toa) là gì?** Là mỗi mảnh `uint64_t` (64 bit). Một số 512-bit được ghép từ 8 word nối đuôi nhau.
> - **Little-Endian là gì?** Là quy ước xếp **hàng nhỏ nhất ở đầu mảng** (`digits[0]` là hàng đơn vị, `digits[7]` là hàng cao nhất). Giá trị thực: $X = \sum_{i=0}^{7} \text{digits}[i] \cdot (2^{64})^i$.
> - **Constructor là gì?** Là hàm đặc biệt trùng tên với `struct` (`uint512_t()`), tự động chạy ngay lúc bạn khai báo biến mới (ví dụ `uint512_t x;`) để dọn sạch rác bộ nhớ về `0`.
> - **Mẹo đọc code cho người mới:** Các hàm dưới đây đều nhận đầu vào dạng `const &` (chỉ đọc) rồi tự khai báo một biến cục bộ mới (thường tên là `res` hoặc `rem`) để tính và `return` về. Riêng các vòng lặp **đếm ngược** từ `7` về `0` bắt buộc dùng `int i = 7; i >= 0; i--` (không được dùng `size_t` vì `size_t` không có số âm, `0 - 1` sẽ vòng ngược lên $2^{64}-1$ gây lặp vô tận!).

**Full code `src/u512.h`:**
```cpp
#ifndef U512_H
#define U512_H

#define uint128_t __uint128_t
#include <iomanip>
#include <iostream>
#include <stddef.h>
#include <stdint.h>
#include <string.h>

using namespace std;

struct uint512_t
{
    uint64_t digits[8];

    // Constructor mặc định khởi tạo mảng toàn số 0
    uint512_t()
    {
        for (size_t i = 0; i < 8; i++)
        {
            digits[i] = 0;
        }
    }
};

uint512_t operator+(const uint512_t &a, const uint512_t &b);
uint512_t operator-(const uint512_t &a, const uint512_t &b);
bool operator==(const uint512_t &a, const uint512_t &b);
bool operator<(const uint512_t &a, const uint512_t &b);
bool operator>(const uint512_t &a, const uint512_t &b);
bool operator>=(const uint512_t &a, const uint512_t &b);
bool operator<=(const uint512_t &a, const uint512_t &b);

bool is_zero(const uint512_t &a);                    // kiem tra so 0
bool is_odd(const uint512_t &a);                     // kiem tra so le
int get_bit(const uint512_t &a, int i);              // doc bit thu i (0..511)
void set_bit(uint512_t &a, int i);                   // bat bit thu i (0..511)
uint512_t operator<<(const uint512_t &a, int shift); // dich trai 1 bit
uint512_t operator>>(const uint512_t &a, int shift); // dich phai 1 bit
void print_hex(const uint512_t &a);                  // in dang hex chuan

#endif
```

**Full code `src/u512.cpp`:** *(Đã tách từng hàm xuống ngay phía trên phần giải thích tương ứng bên dưới để bạn đối chiếu tức thì.)*

#### 1. [`uint512_t()`](project_01_source/src/u512.h#L17) (Constructor mặc định trong `u512.h`)
```cpp
uint512_t()
{
    for (size_t i = 0; i < 8; i++)
    {
        digits[i] = 0;
    }
}
```
- **Chức năng:** Khi vừa khai báo `uint512_t x;`, tự động gán cả 8 toa `digits[0..7] = 0` để tránh rác bộ nhớ.

#### 2. [`operator==`](project_01_source/src/u512.cpp#L4), [`operator<`](project_01_source/src/u512.cpp#L15), [`operator>`](project_01_source/src/u512.cpp#L25), [`operator<=`](project_01_source/src/u512.cpp#L29), [`operator>=`](project_01_source/src/u512.cpp#L33)
```cpp
// 1. So sanh bang: tat ca 8 toa deu phai giong nhau
bool operator==(const uint512_t &a, const uint512_t &b)
{
    for (size_t i = 0; i < 8; i++)
    {
        if (a.digits[i] != b.digits[i])
            return false;
    }
    return true;
}

// 2. So sanh nho hon: duyet tu toa cao nhat (7) xuong toa thap nhat (0)
bool operator<(const uint512_t &a, const uint512_t &b)
{
    for (int i = 7; i >= 0; i--)
    {
        if (a.digits[i] != b.digits[i])
            return a.digits[i] < b.digits[i];
    }
    return false;
}

bool operator>(const uint512_t &a, const uint512_t &b)  { return b < a; }
bool operator<=(const uint512_t &a, const uint512_t &b) { return !(b < a); }
bool operator>=(const uint512_t &a, const uint512_t &b) { return !(a < b); }
```
- **Cơ chế:**
  - `==`: Duyệt từ `0 -> 7`, chỉ cần 1 toa khác nhau là `false`.
  - `<`: Duyệt ngược từ toa cao nhất **`7` xuống `0`**. Gặp toa đầu tiên khác nhau thì so luôn 2 toa đó và trả kết quả.
  - `>`, `<=`, `>=` suy ra từ `<` (`b < a`, `!(b < a)`, `!(a < b)`).
- **Ví dụ chạy tay (mô phỏng hệ 10):** So sánh `a = 4120` (`[4, 1, 2, 0]`) và `b = 3999` (`[3, 9, 9, 9]`):
  - Duyệt từ hàng cao nhất `i = 3`: thấy `4 != 3` $\implies$ trả về `4 < 3` = **`false`** ngay lập tức, không cần xét `120` và `999`.

#### 3. [`operator+`](project_01_source/src/u512.cpp#L39) (Phép cộng có nhớ)
```cpp
// 3. Phep cong co nho: dung uint128_t de khong sot bit carry
uint512_t operator+(const uint512_t &a, const uint512_t &b)
{
    uint512_t res;
    uint64_t carry = 0;
    for (size_t i = 0; i < 8; i++)
    {
        uint128_t sum = (uint128_t)a.digits[i] + b.digits[i] + carry;
        res.digits[i] = (uint64_t)sum;
        carry = (uint64_t)(sum >> 64); // bit thu 64 day sang toa ke tiep
    }
    return res;
}
```
- **Cơ chế:** Cộng từng toa từ `0 -> 7` bằng thùng 128 bit `sum = (uint128_t)a.digits[i] + b.digits[i] + carry`. Lấy 64 bit thấp vào `res.digits[i]`, đẩy bit tràn `sum >> 64` sang `carry` của toa kế tiếp.
- **Ví dụ chạy tay (coi mỗi toa là 1 chữ số hệ 10, tức $2^{64} \leftrightarrow 10$):** Tính `29 + 5`:
  - `a = [2, 9]`, `b = [0, 5]`, `carry = 0`.
  - `i = 0`: `sum = 9 + 5 + 0 = 14` $\implies$ `res[0] = 14 % 10 = 4`, `carry = 14 / 10 = 1`.
  - `i = 1`: `sum = 2 + 0 + 1 = 3` $\implies$ `res[1] = 3`, `carry = 0`.
  - Kết quả: `[3, 4]` = **`34`**.

#### 4. [`operator-`](project_01_source/src/u512.cpp#L52) (Phép trừ có mượn)
```cpp
// 4. Phep tru co muon: luon dam bao a >= b
uint512_t operator-(const uint512_t &a, const uint512_t &b)
{
    uint512_t res;
    if (a < b)
        return res; // Tra ve 0 de chong underflow voi so khong dau
    uint64_t borrow = 0;
    for (size_t i = 0; i < 8; i++)
    {
        uint128_t sub = (uint128_t)b.digits[i] + borrow;
        if (a.digits[i] < sub)
        {
            // Thieu -> muon 2^64 tu toa (i + 1)
            res.digits[i] = (uint64_t)(((uint128_t)1 << 64) + a.digits[i] - sub);
            borrow = 1;
        }
        else
        {
            // Du -> tru thang
            res.digits[i] = (uint64_t)(a.digits[i] - sub);
            borrow = 0;
        }
    }
    return res;
}
```
- **Cơ chế:** Chặn `if (a < b) return 0;` để chống số âm. Duyệt `0 -> 7`: tính `sub = b.digits[i] + borrow`. Nếu `a.digits[i] < sub` thì mượn $2^{64}$ (`((uint128_t)1 << 64) + a.digits[i] - sub`) và đặt `borrow = 1`; ngược lại trừ thẳng và đặt `borrow = 0`.
- **Ví dụ chạy tay (hệ 10):** Tính `34 - 5`:
  - `a = [3, 4]`, `b = [0, 5]`, `borrow = 0`.
  - `i = 0`: `sub = 5 + 0 = 5`. Thấy `4 < 5` $\implies$ mượn `10`: `res[0] = 10 + 4 - 5 = 9`, `borrow = 1`.
  - `i = 1`: `sub = 0 + 1 = 1`. Thấy `3 >= 1` $\implies$ `res[1] = 3 - 1 = 2`, `borrow = 0`.
  - Kết quả: `[2, 9]` = **`29`**.

#### 5. [`is_zero(a)`](project_01_source/src/u512.cpp#L78) & [`is_odd(a)`](project_01_source/src/u512.cpp#L89)
```cpp
// Kiem tra so 0
bool is_zero(const uint512_t &a)
{
    for (size_t i = 0; i < 8; i++)
    {
        if (a.digits[i] != 0)
            return false;
    }
    return true;
}

// Kiem tra so le: chi can nhin bit 0 cua toa 0
bool is_odd(const uint512_t &a)
{
    return (a.digits[0] & 1ULL) == 1ULL;
}
```
- **Cơ chế:**
  - `is_zero`: Cả 8 toa đều bằng `0` mới trả về `true`.
  - `is_odd`: Chỉ nhìn bit 0 của toa thấp nhất `(a.digits[0] & 1ULL) == 1ULL`.
- **Ví dụ:** Số có `digits[0] = 14` (`...1110_2`) $\to$ `14 & 1 = 0` (`false`, số chẵn). Số `digits[0] = 15` (`...1111_2`) $\to$ `15 & 1 = 1` (`true`, số lẻ).

#### 6. [`get_bit(a, i)`](project_01_source/src/u512.cpp#L95) & [`set_bit(a, i)`](project_01_source/src/u512.cpp#L101)
```cpp
// Doc bit thu i (0..511)
int get_bit(const uint512_t &a, int i)
{
    return (int)((a.digits[i / 64] >> (i % 64)) & 1ULL);
}

// Bat bit thu i (0..511) len 1
void set_bit(uint512_t &a, int i)
{
    a.digits[i / 64] |= (1ULL << (i % 64));
}
```
- **Cơ chế:** Chia 512 bit thành 8 hàng, mỗi hàng 64 bit:
  - Chỉ số toa: `i / 64`
  - Vị trí bit trong toa: `i % 64`
- **Ví dụ chạy tay:** Với bit `i = 130`:
  - Thuộc toa `130 / 64 = 2` (`digits[2]`).
  - Nằm ở vị trí bit `130 % 64 = 2` trong `digits[2]`.
  - `set_bit(a, 130)` làm `a.digits[2] |= (1ULL << 2)` (tức cộng thêm $2^2 = 4$ vào toa `2`).

#### 7. [`operator<<`](project_01_source/src/u512.cpp#L107) (Dịch trái 1 bit = Nhân 2)
```cpp
// Dich trai 1 bit (nhan 2) lap lai shift lan
uint512_t operator<<(const uint512_t &a, int shift)
{
    uint512_t res = a;
    for (int s = 0; s < shift; s++)
    {
        uint64_t carry_bit = 0;
        for (size_t i = 0; i < 8; i++)
        {
            uint64_t next_carry = (res.digits[i] >> 63) & 1ULL; // lay bit 63 sap tran
            res.digits[i] = (res.digits[i] << 1) | carry_bit;
            carry_bit = next_carry;
        }
    }
    return res;
}
```
- **Cơ chế:** Duyệt từ toa `0 -> 7`. Trước khi dịch toa `i`, lấy trước bit cao nhất (bit `63`) sắp tràn để làm `next_carry`. Dịch trái toa `i` rồi nhét `carry_bit` của toa trước vào bit `0`.
- **Ví dụ chạy tay (mô hình 2 toa 4-bit, giá trị $25 = 1 \cdot 16 + 9$):**
  - `a = [0001, 1001]` (`digits[1] = 1`, `digits[0] = 9`), `carry_bit = 0`.
  - `i = 0` (`1001`): bit cao nhất là `1` (`next_carry = 1`). Dịch trái thành `0010`, ghép `carry_bit = 0` $\implies$ `res[0] = 0010` (`2`). Cập nhật `carry_bit = 1`.
  - `i = 1` (`0001`): bit cao nhất là `0` (`next_carry = 0`). Dịch trái thành `0010`, ghép `carry_bit = 1` vào bit 0 $\implies$ `res[1] = 0011` (`3`).
  - Kết quả: `[0011, 0010]` = $3 \cdot 16 + 2 =$ **`50`** ($25 \times 2$!).

#### 8. [`operator>>`](project_01_source/src/u512.cpp#L124) (Dịch phải 1 bit = Chia nguyên cho 2)
```cpp
// Dich phai 1 bit (chia 2) lap lai shift lan
uint512_t operator>>(const uint512_t &a, int shift)
{
    uint512_t res = a;
    for (int s = 0; s < shift; s++)
    {
        uint64_t carry_bit = 0;
        for (int i = 7; i >= 0; i--)
        {
            uint64_t next_carry = res.digits[i] & 1ULL; // lay bit 0 sap roi ra
            res.digits[i] = (res.digits[i] >> 1) | (carry_bit << 63);
            carry_bit = next_carry;
        }
    }
    return res;
}
```
- **Cơ chế:** Duyệt ngược từ toa `7 -> 0`. Lấy trước bit thấp nhất (bit `0`) sắp rơi ra làm `next_carry`. Dịch phải toa `i` rồi nhét `carry_bit` của toa cao hơn vào bit `63` (vị trí cao nhất).
- **Ví dụ chạy tay (mô hình 2 toa 4-bit, giá trị $50 = 3 \cdot 16 + 2$):**
  - `a = [0011, 0010]`, `carry_bit = 0`.
  - `i = 1` (`0011`): bit `0` là **`1`** (`next_carry = 1`). Dịch phải thành `0001`, ghép `carry_bit = 0` vào đầu $\implies$ `res[1] = 0001` (`1`). Cập nhật `carry_bit = 1`.
  - `i = 0` (`0010`): bit `0` là `0`. Dịch phải thành `0001`, ghép `carry_bit(1)` vào đầu (bit cao nhất của toa 4-bit) $\implies$ `res[0] = 1001` (`9`).
  - Kết quả: `[0001, 1001]` = $1 \cdot 16 + 9 =$ **`25`** ($50 / 2$!).

#### 9. [`print_hex(a)`](project_01_source/src/u512.cpp#L141)
```cpp
// In dang Hex chuan: du 16 ky tu moi toa (dem so 0 o dau)
void print_hex(const uint512_t &a)
{
    std::cout << "0x";
    for (int i = 7; i >= 0; i--)
    {
        std::cout << std::hex << std::setw(16) << std::setfill('0') << a.digits[i];
    }
    std::cout << std::dec << "\n";
}
```
- **Cơ chế:** In `"0x"`, rồi duyệt từ toa cao `7` xuống `0`, mỗi toa in đủ **16 ký tự Hex** (có đệm số `0` ở đầu).
- **Ví dụ tại sao phải đệm `0`:** Nếu `digits[1] = 0x1` và `digits[0] = 0x5`, nếu không đệm `0`, màn hình sẽ in dính thành `0x15` (sai hoàn toàn!) thay vì `0x00000000000000010000000000000005`.

---

### B. File [`dh.cpp`](project_01_source/src/dh.cpp) (Chặng 2, 3, 4 — Modulo, Nguyên tố & CSPRNG)

> **Định nghĩa nền tảng trước khi đọc code:**
> - **Modulo (`x mod p`) là gì?** Là **phép chia lấy phần dư** (ví dụ đồng hồ 12 giờ: `14 mod 12 = 2`). Mọi kết quả sau khi `mod p` luôn nằm gọn trong `[0, p - 1]`.
> - **Overflow & Underflow là gì?** *Overflow* (tràn trên) xảy ra khi cộng vượt quá sức chứa tối đa của biến (ví dụ vượt $2^{512}-1$) làm mất bit đầu; *Underflow* (tràn dưới) xảy ra khi lấy số nhỏ trừ số lớn trên kiểu không dấu làm kết quả vòng ngược thành số cực lớn.
> - **Bù hai (`~p + 1`) là gì?** Là cách máy tính biến phép trừ `-p` thành phép cộng `2^512 - p` (bằng cách lật ngược toàn bộ bit `~p` rồi cộng `1`), giúp trừ `p` mà không cần biến 513-bit.
> - **Hợp số giả nguyên tố & Miller-Rabin là gì?** *Số nguyên tố* chỉ chia hết cho `1` và chính nó. *Hợp số giả nguyên tố* là hợp số "đóng giả" vượt qua được phép thử Fermat. *Miller-Rabin* là thuật toán kiểm tra nhiều vòng (40 vòng) để "vạch mặt" hợp số đóng giả với xác suất sai cực nhỏ ($< 2^{-80}$).
> - **Safe Prime (`p = 2q + 1`) là gì?** Là số nguyên tố $p$ mà $q = (p - 1)/2$ cũng là số nguyên tố (gọi $q$ là *Sophie Germain Prime*). Cấu trúc này giúp khóa nhóm $\mathbb{Z}_p^*$ lại, chống bị bẻ khóa bằng cách chia nhỏ nhóm.

**Full code `src/dh.h`:**
```cpp
#ifndef DH_H
#define DH_H

#include "prng.h"
#include "u512.h"
#include <stdint.h>

uint512_t mod_u512(const uint512_t &x, const uint512_t &p);                    // Chia lay du nhi phan
uint512_t add_mod(const uint512_t &x, const uint512_t &y, const uint512_t &p); // cong mo-dun
uint512_t mul_mod(const uint512_t &x, const uint512_t &y, const uint512_t &p); // nhan mo-dun

uint512_t modular_exponentiation(const uint512_t &base, const uint512_t &exp, const uint512_t &mod); // luy thua mo-dun
bool is_prime_miller_rabin(prng_ctx *ctx, const uint512_t &n, int k = 40); // ham kiem tra nguyen to Miller-Rabin
uint512_t generate_safe_prime(prng_ctx *ctx, size_t bitsize = 512);
uint512_t generate_private_key(prng_ctx *ctx, const uint512_t &p);

#endif
```

**Full code `src/dh.cpp`:** *(Đã tách từng hàm xuống ngay phía trên phần giải thích tương ứng bên dưới để bạn đối chiếu tức thì.)*

#### 10. [`mod_u512(x, p)`](project_01_source/src/dh.cpp#L4) — Chia lấy dư nhị phân *(Giáo trình tr. 27)*
```cpp
// 1. Chia lay du nhi phan: tinh x % p (chia tung bit tu cao xuong thap)
uint512_t mod_u512(const uint512_t &x, const uint512_t &p)
{
    uint512_t rem;
    if (is_zero(p))
        return rem; // Tranh chia cho 0
    if (x < p)
        return x;

    for (int i = 511; i >= 0; i--)
    {
        int overflow_bit = get_bit(rem, 511); // Giu bit cao nhat phong truong hop p lon hon 2^511
        rem = rem << 1;
        if (get_bit(x, i) == 1)
            set_bit(rem, 0);

        if (overflow_bit == 1)
        {
            // Gia tri thuc la 2^512 + rem, tru di p bang cach cong (2^512 - p)
            uint512_t inv_p;
            for (size_t j = 0; j < 8; j++)
                inv_p.digits[j] = ~p.digits[j];
            uint512_t one;
            one.digits[0] = 1;
            rem = rem + (inv_p + one);
        }
        else if (rem >= p)
        {
            rem = rem - p;
        }
    }
    return rem;
}
```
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
```cpp
// 2. Cong mo-dun chong tran: tinh (x + y) % p
uint512_t add_mod(const uint512_t &x, const uint512_t &y, const uint512_t &p)
{
    uint512_t a = mod_u512(x, p);
    uint512_t b = mod_u512(y, p);
    uint512_t p_minus_b = p - b;
    if (a >= p_minus_b)
        return a - p_minus_b; // Tuong duong (a + b) - p nhung khong tran 512-bit
    return a + b;
}
```
- **Cơ chế:** Đưa `a = x % p`, `b = y % p` về nhỏ hơn `p`. Thay vì tính `(a + b) >= p` (dễ tràn 512-bit), đổi vế thành `if (a >= p - b) return a - (p - b);`.
- **Ví dụ chạy tay:** Tính `add_mod(8, 7, 11)`:
  - `a = 8`, `b = 7`, `p = 11`.
  - Tính `p - b = 11 - 7 = 4`.
  - Kiểm tra `a >= p - b`: `8 >= 4` (**Đúng!**) $\implies$ trả về `8 - 4` = **`4`** (khớp $(8 + 7) \bmod 11 = 4$, mà suốt quá trình không hề tạo ra số `15` vượt ngưỡng `11`!).

#### 12. [`mul_mod(x, y, p)`](project_01_source/src/dh.cpp#L49) — Nhân mô-đun nhị phân *(Giáo trình tr. 38: `mulMod`)*
```cpp
// 3. Nhan mo-dun nhi phan (Binary Add-and-Shift, trang 38 giao trinh)
uint512_t mul_mod(const uint512_t &x, const uint512_t &y, const uint512_t &p)
{
    uint512_t res; // Khoi tao = 0
    uint512_t a = mod_u512(x, p);
    uint512_t b = mod_u512(y, p);

    for (int i = 0; i < 512; i++)
    {
        if (get_bit(b, i) == 1)
            res = add_mod(res, a, p);
        a = add_mod(a, a, p); // Nhan doi a (mod p)
    }
    return res;
}
```
- **Cơ chế:** Tách $y = \sum y_i 2^i$. Duyệt `i = 0 -> 511`: nếu bit `i` của `y` bật thì cộng dồn `a` vào `res` (bằng `add_mod`), sau mỗi bước nhân đôi `a` bằng `add_mod(a, a, p)`.
- **Ví dụ chạy tay:** Tính `mul_mod(7, 5, 11)` (`a = 7`, `b = 5 = 0101_2`, `res = 0`):
  - `i = 0` (bit `1`): `res = (0 + 7) % 11 = 7`; nhân đôi `a = (7 + 7) % 11 = 3`.
  - `i = 1` (bit `0`): `res` giữ `7`; nhân đôi `a = (3 + 3) % 11 = 6`.
  - `i = 2` (bit `1`): `res = (7 + 6) % 11 = 2`; nhân đôi `a = (6 + 6) % 11 = 1`.
  - Kết quả: **`2`** ($35 \bmod 11 = 2$).

#### 13. [`modular_exponentiation(base, exp, mod)`](project_01_source/src/dh.cpp#L65) — Lũy thừa mô-đun *(Giáo trình tr. 38: `powerMod`)*
```cpp
// 4. Luy thua mo-dun (Square-and-Multiply, trang 38 giao trinh)
uint512_t modular_exponentiation(const uint512_t &base, const uint512_t &exp, const uint512_t &mod)
{
    uint512_t res;
    res.digits[0] = 1; // Khoi tao = 1
    res = mod_u512(res, mod);
    uint512_t b = mod_u512(base, mod);

    for (int i = 0; i < 512; i++)
    {
        if (get_bit(exp, i) == 1)
            res = mul_mod(res, b, mod);
        b = mul_mod(b, b, mod); // Binh phuong b (mod p)
    }
    return res;
}
```
- **Cơ chế:** Y hệt `mul_mod`, chỉ thay `res = 1` và thay phép cộng dồn bằng nhân dồn `mul_mod`, thay nhân đôi bằng bình phương `b = mul_mod(b, b, mod)`.
- **Ví dụ chạy tay:** Tính $5^6 \bmod 23$ (`b = 5`, `exp = 6 = 0110_2`, `res = 1`):
  - `i = 0` (bit `0`): giữ `res = 1`; bình phương `b = 5^2 % 23 = 2`.
  - `i = 1` (bit `1`): `res = (1 * 2) % 23 = 2`; bình phương `b = 2^2 % 23 = 4`.
  - `i = 2` (bit `1`): `res = (2 * 4) % 23 = 8`; bình phương `b = 4^2 % 23 = 16`.
  - Các bit `3..511` đều là `0` $\implies$ Kết quả: **`8`**.

#### 14. [`random_u512_bits(ctx, bitsize, force_odd)`](project_01_source/src/dh.cpp#L82)
```cpp
// Ham phu: sinh so ngau nhien co do dai dung bitsize bit (va ep thanh so le neu odd = true)
static uint512_t random_u512_bits(prng_ctx *ctx, size_t bitsize, bool force_odd)
{
    uint512_t res;
    for (size_t i = 0; i < 8; i++)
        res.digits[i] = prng_next_u64(ctx);

    // Xoa cac bit cao vuot qua bitsize
    for (int i = 511; i >= (int)bitsize; i--)
        res.digits[i / 64] &= ~(1ULL << (i % 64));

    if (bitsize > 0)
        set_bit(res, (int)bitsize - 1); // Bat bit cao nhat de du do dai bit
    if (force_odd)
        set_bit(res, 0); // Bat bit 0 de thanh so le
    return res;
}
```
- **Cơ chế:** Gọi `prng_next_u64` 8 lần lấy 512 bit ngẫu nhiên chuẩn Keccak/SHAKE-128, cắt sạch các bit từ `bitsize` tới `511`, bật bit `bitsize - 1` thành `1` (để số đủ độ dài bit yêu cầu), và bật bit `0` nếu cần số lẻ.
- **Ví dụ (thu nhỏ `bitsize = 5, force_odd = true`):**
  - Sinh ngẫu nhiên ra `10110110_2`.
  - Xóa bit `5..7` $\to$ `00010110_2`.
  - Bật bit `4` (`bitsize - 1`) $\to$ `00010110_2` (nằm trong `[16..31]`, đảm bảo đủ 5 bit!).
  - Bật bit `0` (`force_odd`) $\to$ `00010111_2` = **`23`** (số lẻ 5-bit!).

#### 15. [`mod_small(a, s)`](project_01_source/src/dh.cpp#L100)
```cpp
// Ham phu: tinh nhanh (a % s) voi s nho (dung de sang so nguyen to nho)
static uint64_t mod_small(const uint512_t &a, uint64_t s)
{
    uint64_t rem = 0;
    for (int i = 7; i >= 0; i--)
        rem = (uint64_t)((((uint128_t)rem << 64) | a.digits[i]) % s);
    return rem;
}
```
- **Cơ chế:** Chia nhanh một số 512-bit cho một số nhỏ `s` (`3..233`) bằng cách duyệt từ `digits[7]` xuống `digits[0]` giống hệt cách chia tay hồi tiểu học.
- **Ví dụ chạy tay (hệ 10):** Tính `234 % 7`:
  - `rem = 0`
  - Lấy chữ số `2`: `(0 * 10 + 2) % 7 = 2`
  - Hạ chữ số `3` ghép vào: `(2 * 10 + 3) % 7 = 23 % 7 = 2`
  - Hạ chữ số `4` ghép vào: `(2 * 10 + 4) % 7 = 24 % 7 = 3` $\implies$ dư **`3`**.
  - *(Trong code thay `10` bằng $2^{64}$, tức `(rem << 64) | a.digits[i]` nằm gọn trong `uint128_t`!)*

#### 16. [`is_prime_miller_rabin(ctx, n, k)`](project_01_source/src/dh.cpp#L109) — Kiểm tra nguyên tố xác suất
```cpp
// 5. Kiem tra nguyen to Miller-Rabin (k = 40 -> sai so < 2^-80)
bool is_prime_miller_rabin(prng_ctx *ctx, const uint512_t &n, int k)
{
    uint512_t two, three, one;
    one.digits[0] = 1; two.digits[0] = 2; three.digits[0] = 3;

    if (n < two) return false;
    if (n == two || n == three) return true;
    if (!is_odd(n)) return false;

    // Phan ra n - 1 = 2^r * m (m le)
    uint512_t n_minus_1 = n - one;
    uint512_t m = n_minus_1;
    int r = 0;
    while (!is_odd(m))
    {
        m = m >> 1;
        r++;
    }

    // Khoi tao gioi han sinh co so ngau nhien a trong [2, n - 2]
    uint512_t range = n - three; // n - 3

    for (int round = 0; round < k; round++)
    {
        uint512_t rand_val = random_u512_bits(ctx, 512, false);
        uint512_t a = mod_u512(rand_val, range) + two;

        uint512_t x = modular_exponentiation(a, m, n);
        if (x == one || x == n_minus_1)
            continue;

        bool passed = false;
        for (int j = 0; j < r - 1; j++)
        {
            x = mul_mod(x, x, n);
            if (x == n_minus_1) { passed = true; break; }
            if (x == one) return false; // Chac chan la hop so
        }
        if (!passed) return false; // Chac chan la hop so
    }
    return true;
}
```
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
```cpp
// 6. Sinh Safe Prime p = 2q + 1 (p va q deu la so nguyen to)
uint512_t generate_safe_prime(prng_ctx *ctx, size_t bitsize)
{
    // Bang 50 so nguyen to nho dau tien (bo qua 2) de loc nhanh ~90% hop so
    static const uint64_t small_primes[] = {3,   5,   7,   11,  13,  17,  19,  23,  29,  31,  37,  41,  43,
                                            47,  53,  59,  61,  67,  71,  73,  79,  83,  89,  97,  101, 103,
                                            107, 109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167, 173,
                                            179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233};
    const size_t num_small = sizeof(small_primes) / sizeof(small_primes[0]);

    uint512_t one;
    one.digits[0] = 1;

    while (true)
    {
        // Sinh ung vien le q co (bitsize - 1) bit
        uint512_t q = random_u512_bits(ctx, bitsize - 1, true);

        // Bo loc nhanh: kiem tra ca q va p = 2q + 1 co chia het cho so nho khong
        bool composite = false;
        for (size_t i = 0; i < num_small; i++)
        {
            uint64_t sp = small_primes[i];
            uint64_t rem_q = mod_small(q, sp);
            if (rem_q == 0 || (2 * rem_q + 1) % sp == 0)
            {
                composite = true;
                break;
            }
        }
        if (composite)
            continue;

        // Vuot qua bo loc moi goi Miller-Rabin cho q, roi den p = 2q + 1
        if (!is_prime_miller_rabin(ctx, q, 40))
            continue;

        uint512_t p = (q << 1) + one;
        if (is_prime_miller_rabin(ctx, p, 40))
            return p;
    }
}
```
- **Cơ chế 3 tầng lọc tốc độ:**
  1. Sinh ứng viên lẻ $q$ có `bitsize - 1` bit (với 512-bit thì $q$ có 511 bit, nhân đôi cộng 1 lên $p = 2q + 1$ thành đúng 512 bit!).
  2. **Bộ lọc 50 số nhỏ:** Gọi `rem_q = mod_small(q, sp)`. Nếu `rem_q == 0` (tức $q$ chia hết cho `sp`) **hoặc** `(2 * rem_q + 1) % sp == 0` (tức $p = 2q + 1$ chia hết cho `sp`) $\implies$ loại ngay lập tức không cần gọi Miller-Rabin!
  3. Chạy `is_prime_miller_rabin` cho $q$ $\to$ đạt mới tính `p = (q << 1) + 1` và kiểm tra tiếp `is_prime_miller_rabin(p)`.

#### 18. [`generate_private_key(ctx, p)`](project_01_source/src/dh.cpp#L207) *(Giáo trình tr. 52)*
```cpp
// 7. Sinh khoa rieng ngau nhien a trong [2, p - 2]
uint512_t generate_private_key(prng_ctx *ctx, const uint512_t &p)
{
    uint512_t two, three;
    two.digits[0] = 2;
    three.digits[0] = 3;
    uint512_t range = p - three;
    uint512_t rand_val = random_u512_bits(ctx, 512, false);
    return mod_u512(rand_val, range) + two;
}
```
- **Cơ chế:** Sinh số ngẫu nhiên 512 bit `rand_val`, tính `mod_u512(rand_val, p - 3) + 2`.
- **Ví dụ nhỏ với `p = 23`:**
  - Yêu cầu khóa riêng $a \in [2, p - 2] = [2, 21]$.
  - Lấy `p - 3 = 20`. Khi chia dư `rand_val % 20`, kết quả luôn nằm trong `[0, 19]`.
  - Cộng thêm `2` $\implies$ kết quả rơi chính xác vào **`[2, 21]`**!

---

### C. File [`main.cpp`](project_01_source/src/main.cpp#L7) (Chặng 5 — Giao thức Diffie-Hellman hoàn chỉnh)

**Full code `src/main.cpp`:**
```cpp
#include "dh.h"
#include "prng.h"
#include "u512.h"
#include <chrono>
#include <iostream>

int main()
{
    // Khoi tao CSPRNG tu nguon entropy he dieu hanh (fips202 / SHAKE-128)
    uint8_t seed[32];
    randombytes(seed, sizeof(seed));
    prng_ctx ctx;
    prng_seed(&ctx, seed, sizeof(seed));

    // Co the thay doi bit_size (toi thieu 512 bit theo yeu cau Lab01)
    const size_t bit_size = 512;
    std::cout << "=== DIFFIE-HELLMAN KEY EXCHANGE (" << bit_size << "-BIT) ===\n";

    // Pha (I): Thiet lap tham so cong khai p (Safe Prime) va phan tu sinh g = 2
    auto t1 = std::chrono::high_resolution_clock::now();
    uint512_t p = generate_safe_prime(&ctx, bit_size);
    auto t2 = std::chrono::high_resolution_clock::now();
    double prime_ms = std::chrono::duration<double, std::milli>(t2 - t1).count();

    uint512_t g;
    g.digits[0] = 2; // Theo Luu y Do an 1: su dung g = 2

    std::cout << "[1] Safe Prime p (" << prime_ms << " ms):\n    ";
    print_hex(p);
    std::cout << "[2] Generator g:\n    ";
    print_hex(g);

    // Pha (II): Sinh khoa bi mat a, b trong [2, p - 2] va tinh khoa cong khai A, B
    uint512_t a = generate_private_key(&ctx, p);
    uint512_t b = generate_private_key(&ctx, p);

    auto t3 = std::chrono::high_resolution_clock::now();
    uint512_t A = modular_exponentiation(g, a, p);
    uint512_t B = modular_exponentiation(g, b, p);

    // Pha (III): Alice va Bob tinh bi mat chung
    uint512_t alice_secret = modular_exponentiation(B, a, p);
    uint512_t bob_secret = modular_exponentiation(A, b, p);
    auto t4 = std::chrono::high_resolution_clock::now();
    double dh_ms = std::chrono::duration<double, std::milli>(t4 - t3).count();

    std::cout << "[3] Khoa cong khai Alice (A = g^a mod p):\n    ";
    print_hex(A);
    std::cout << "[4] Khoa cong khai Bob   (B = g^b mod p):\n    ";
    print_hex(B);

    std::cout << "[5] Bi mat chung Alice nhan duoc:\n    ";
    print_hex(alice_secret);
    std::cout << "[6] Bi mat chung Bob   nhan duoc:\n    ";
    print_hex(bob_secret);

    std::cout << "[7] Xac minh trung khop (Alice == Bob): "
              << (alice_secret == bob_secret ? "THANH CONG (TRUE)" : "THAT BAI (FALSE)") << "\n";
    std::cout << "[8] Thoi gian tinh 4 phep ExpMod: " << dh_ms << " ms\n";

    return 0;
}
```

1. **Khởi tạo CSPRNG:** Xin 32 bytes entropy thật từ hệ điều hành (`randombytes`) để gieo hạt (`prng_seed`) cho SHAKE-128.
2. **Pha (I) — Tham số công khai:** Sinh Safe Prime $p$ (512-bit), đặt $g = 2$.
3. **Pha (II) — Trao đổi công khai:** Alice sinh bí mật $a$, tính $A = g^a \bmod p$; Bob sinh bí mật $b$, tính $B = g^b \bmod p$.
4. **Pha (III) — Tính bí mật chung & Kiểm chứng:** Alice tính $s_A = B^a \bmod p$, Bob tính $s_B = A^b \bmod p$, so sánh `alice_secret == bob_secret` và in kết quả đo thời gian.

---

### D. Thư viện CSPRNG có sẵn của giảng viên ([`lib/fips202/prng.cpp`](project_01_source/lib/fips202/prng.cpp))

> **Định nghĩa nền tảng trước khi đọc code:**
> - **PRNG vs CSPRNG là gì?** *PRNG* là bộ sinh số giả ngẫu nhiên thông thường (như `rand()`, có quy luật toán học nên đoán được). *CSPRNG* (*Cryptographically Secure PRNG*) là bộ sinh số ngẫu nhiên **an toàn mật mã** — dù biết hàng triệu số trước đó cũng không đoán được số tiếp theo.
> - **Entropy & Seed (Hạt giống) là gì?** *Entropy* là độ ngẫu nhiên thật lấy từ phần cứng/hệ điều hành (nhiễu nhiệt CPU, thời gian gõ phím...). *Seed* là cụm 32 byte ngẫu nhiên ban đầu dùng để "khởi động" máy sinh số.
> - **SHAKE-128 & XOF là gì?** *SHAKE-128* là thuật toán thuộc chuẩn băm SHA-3 (FIPS 202). *XOF* (*eXtendable-Output Function*) nghĩa là hàm đầu ra mở rộng — thay vì chỉ xuất ra cố định 256 bit như SHA-256, bạn có thể rút ra **bao nhiêu bit tùy ý** (512, 1024 bit...).
> - **Cấu trúc Sponge (Miếng bọt biển) là gì?** Là cơ chế hoạt động của SHAKE-128 gồm 2 pha: **Hút vào (Absorb)** hạt giống ban đầu, rồi **Vắt ra (Squeeze)** các byte ngẫu nhiên mỗi khi cần.
>
> *Lưu ý:* Đây là bộ 5 hàm trong [`prng.cpp`](project_01_source/lib/fips202/prng.cpp) mà chương trình của mình gọi tới (khác với [`main_prng.cpp`](project_01_source/src/main_prng.cpp) mẫu dùng `"seed"` cố định chỉ để thử nghiệm, bài chính [`main.cpp`](project_01_source/src/main.cpp#L10-L13) dùng `randombytes` lấy entropy thật).

#### 19. [`randombytes(out, outlen)`](project_01_source/lib/fips202/prng.cpp#L5)
```cpp
void randombytes(uint8_t *out, uint8_t outlen)
{
#ifdef _WIN32
    if (BCryptGenRandom(NULL, out, outlen, BCRYPT_USE_SYSTEM_PREFERRED_RNG) != 0)
        abort();
#else
    ssize_t ret;
    while (outlen > 0)
    {
        ret = getrandom(out, outlen, 0);
        if ((ret == -1) && (errno == EINTR))
            continue;
        else if (ret < 0)
            abort();
        out += ret;
        outlen -= ret;
    }
#endif
}
```
- **Định nghĩa:** Hàm xin `outlen` byte ngẫu nhiên thật (entropy) trực tiếp từ nhân hệ điều hành.
- **Cơ chế:**
  - Trên **Windows** (`#ifdef _WIN32`): gọi `BCryptGenRandom`.
  - Trên **Linux/macOS**: gọi `getrandom()` (lặp lại nếu bị ngắt `EINTR`).
- **Ví dụ:** Trong `main.cpp`, ta xin `32` byte (`256` bit) làm "hạt giống" (`seed`) đầu vào.

#### 20. [`prng_seed(ctx, seed, seedlen)`](project_01_source/lib/fips202/prng.cpp#L25) — Pha nạp hạt giống vào "Bọt biển"
```cpp
void prng_seed(prng_ctx *ctx, const uint8_t *seed, size_t seedlen)
{
    shake128_init(&ctx->sponge);
    shake128_absorb(&ctx->sponge, seed, seedlen);
    shake128_finalize(&ctx->sponge);
}
```
- **Định nghĩa các hàm con của `fips202`:**
  1. `shake128_init(&ctx->sponge)` (**Initialize = Khởi tạo**): Vắt khô và dọn sạch miếng bọt biển `sponge` về trạng thái `0` ban đầu.
  2. `shake128_absorb(&ctx->sponge, seed, seedlen)` (**Absorb = Hút/Thấm**): Cho miếng bọt biển **hút** toàn bộ `32` byte `seed` vào trạng thái nội bộ bên trong.
  3. `shake128_finalize(&ctx->sponge)` (**Finalize = Hoàn tất**): Đóng nắp pha hút (thêm bit đệm chuẩn SHA-3), báo hiệu đã nạp xong hạt giống và sẵn sàng chuyển sang pha vắt số ngẫu nhiên.

#### 21. [`prng_next_u16(ctx)`](project_01_source/lib/fips202/prng.cpp#L32), [`prng_next_u32(ctx)`](project_01_source/lib/fips202/prng.cpp#L39), [`prng_next_u64(ctx)`](project_01_source/lib/fips202/prng.cpp#L46)
```cpp
uint16_t prng_next_u16(prng_ctx *ctx)
{
    uint8_t buf[2];
    shake128_squeeze(buf, sizeof(buf), &ctx->sponge);
    return (uint16_t)buf[0] | (uint16_t)(buf[1] << 8);
}

uint32_t prng_next_u32(prng_ctx *ctx)
{
    uint8_t buf[4];
    shake128_squeeze(buf, sizeof(buf), &ctx->sponge);
    return (uint32_t)buf[0] | (uint32_t)(buf[1] << 8) | (uint32_t)(buf[2] << 16) | (uint32_t)(buf[3] << 24);
}

uint64_t prng_next_u64(prng_ctx *ctx)
{
    uint8_t buf[8];
    shake128_squeeze(buf, sizeof(buf), &ctx->sponge);
    uint64_t ret = 0;
    for (size_t i = 0; i < 8; i++)
    {
        ret |= (uint64_t)buf[i] << (8 * i);
    }
    return ret;
}
```
- **Định nghĩa `shake128_squeeze` là gì?**
  - *Squeeze* tiếng Anh nghĩa là **bóp / vắt** (vắt nước ra khỏi miếng bọt biển).
  - Hàm `shake128_squeeze(buf, n, &ctx->sponge)` sẽ **vắt ra đúng `n` byte ngẫu nhiên** vào mảng `buf`, đồng thời tự động xáo trộn lại trạng thái bên trong `ctx->sponge` để lần vắt tiếp theo ra chuỗi hoàn toàn mới!
- **Cơ chế:** Mỗi lần cần số ngẫu nhiên 16 / 32 / 64 bit, ta gọi `shake128_squeeze` vắt ra 2 / 4 / 8 byte rồi ghép lại theo thứ tự **Little-Endian** (`buf[0]` là byte thấp nhất, `buf[i] << (8 * i)`).
- **Ví dụ chạy tay `prng_next_u16`:** Giả sử bọt biển vắt ra `buf[0] = 0x34`, `buf[1] = 0x12`:
  - `buf[1] << 8` = `0x1200`
  - Ghép OR: `0x0034 | 0x1200` = **`0x1234`**!
- **Liên hệ trực tiếp code của trò:** Trong [`random_u512_bits`](project_01_source/src/dh.cpp#L85-L86), ta gọi `prng_next_u64(&ctx)` đúng **8 lần** để vắt đủ `8 × 64 = 512` bit ngẫu nhiên mà không bao giờ phải tự xin `randombytes` liên tục từ OS (vừa nhanh vừa chuẩn FIPS 202!).

---

## PHẦN 3: DEMO TOÀN BỘ LUỒNG CHẠY — TỪ OUTPUT MÀN HÌNH TRUY NGƯỢC VỀ HÀM

> **Mục đích:** Khi chạy `./bin/dh.exe` (hoặc `make run-dh`), nếu thầy chỉ vào **bất kỳ dòng kết quả nào trên màn hình** và hỏi *"Dòng này do hàm nào tính ra, bên trong chạy như thế nào?"*, bạn chỉ cần đối chiếu đúng bảng dưới đây.

### 1. Output thực tế trên màn hình khi chạy chương trình
```text
=== DIFFIE-HELLMAN KEY EXCHANGE (512-BIT) ===
[1] Safe Prime p (67799.7 ms):
    0xa10c9e82d47c830b6ef847e835eb77b14755c142c88cadf2fe8742466582fcb90bb9d6d69ca57cd15b3104899626ebc27625a3c3d4922733f97ea8579554aacf
[2] Generator g:
    0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000002
[3] Khoa cong khai Alice (A = g^a mod p):
    0x2e56a3e53960a9344576c954f305f16adafc30ed76f6c07a17a06e71e70ade7341cb4b664ba35c0bd15f2288767de94495a9be9d26487a81b6cb267a05d00237
[4] Khoa cong khai Bob   (B = g^b mod p):
    0x91ba6101fdd5c8400133b443ec6d287d5328026f24d8602e3e7198172efe8612e86d0283b78075e931bfa3edd3c04680dbd0b806067a70549da87c0ec75acf82
[5] Bi mat chung Alice nhan duoc:
    0x4c23958aefc605a57bfe9044ecc036366b1208861a48d10bd4a48d455c203a1e3da4c65eee2811c0f664e9992699c874caad06cc1871b95f53629cfabeaec2bb
[6] Bi mat chung Bob   nhan duoc:
    0x4c23958aefc605a57bfe9044ecc036366b1208861a48d10bd4a48d455c203a1e3da4c65eee2811c0f664e9992699c874caad06cc1871b95f53629cfabeaec2bb
[7] Xac minh trung khop (Alice == Bob): THANH CONG (TRUE)
[8] Thoi gian tinh 4 phep ExpMod: 116.713 ms
```

### 2. Truy vết từng dòng Output $\to$ Dòng code `main.cpp` $\to$ Chuỗi hàm thực thi

| Thứ tự trên màn hình | Output hiển thị | Dòng code gọi trong [`main.cpp`](project_01_source/src/main.cpp) | Chuỗi hàm bên dưới thực hiện |
| :---: | :--- | :--- | :--- |
| *(Chạy ngầm trước khi in)* | *(Không in ra màn hình)* | [`L10–L13`](project_01_source/src/main.cpp#L10-L13) | 1. `randombytes(seed, 32)` xin 32 bytes entropy từ OS (`BCryptGenRandom` trên Windows / `getrandom` trên Linux).<br>2. `prng_seed(&ctx, seed, 32)` nạp hạt giống vào bọt biển `SHAKE-128`. |
| **Tiêu đề** | `=== DIFFIE-HELLMAN KEY EXCHANGE (512-BIT) ===` | [`L16–L17`](project_01_source/src/main.cpp#L16-L17) | In trực tiếp hằng số `const size_t bit_size = 512;` bằng `std::cout`. |
| **`[1]`** | `Safe Prime p (xxxx ms):`<br>`0x...` (128 ký tự Hex) | [`L20–L23`](project_01_source/src/main.cpp#L20-L23) & [`L28–L29`](project_01_source/src/main.cpp#L28-L29) | 1. `generate_safe_prime(&ctx, bit_size)`:<br>   - Gọi `random_u512_bits(&ctx, 511, true)` $\to$ vắt 8 lần `prng_next_u64` tạo số lẻ 511-bit $q$.<br>   - Gọi `mod_small(q, sp)` lọc 50 số nguyên tố nhỏ cho cả $q$ và $2q+1$ (loại 97,21% hợp số).<br>   - Gọi `is_prime_miller_rabin(&ctx, q, 40)` rồi `p = (q << 1) + 1`, gọi tiếp `is_prime_miller_rabin(&ctx, p, 40)`.<br>2. `std::chrono` đo thời gian chạy `generate_safe_prime` ra `prime_ms`.<br>3. `print_hex(p)` in `digits[7..0]` (mỗi toa 16 ký tự Hex có đệm `0`). |
| **`[2]`** | `Generator g:`<br>`0x000...002` | [`L25–L26`](project_01_source/src/main.cpp#L25-L26) & [`L30–L31`](project_01_source/src/main.cpp#L30-L31) | 1. `uint512_t g;` gọi constructor mặc định đặt cả 8 toa về `0`.<br>2. `g.digits[0] = 2;` gán phần tử sinh $g = 2$.<br>3. `print_hex(g)` in 127 số `0` và số `2` ở cuối. |
| *(Chạy ngầm sinh khóa bí mật)* | *(Không in để giữ bí mật)* | [`L34–L35`](project_01_source/src/main.cpp#L34-L35) | `generate_private_key(&ctx, p)` gọi 2 lần cho `a` và `b`:<br>- Gọi `random_u512_bits(&ctx, 512, false)` lấy số ngẫu nhiên.<br>- Tính `mod_u512(rand_val, p - 3) + 2` để ép $a, b \in [2, p - 2]$. |
| **`[3]`** | `Khoa cong khai Alice (A = g^a mod p):`<br>`0x...` | [`L38`](project_01_source/src/main.cpp#L38) & [`L47–L48`](project_01_source/src/main.cpp#L47-L48) | 1. `modular_exponentiation(g, a, p)` tính $A = g^a \bmod p$ bằng Square-and-Multiply (lặp 512 bit của `a`, gọi `mul_mod` $\to$ `add_mod` $\to$ `mod_u512`).<br>2. `print_hex(A)` in ra màn hình. |
| **`[4]`** | `Khoa cong khai Bob (B = g^b mod p):`<br>`0x...` | [`L39`](project_01_source/src/main.cpp#L39) & [`L49–L50`](project_01_source/src/main.cpp#L49-L50) | 1. `modular_exponentiation(g, b, p)` tính $B = g^b \bmod p$.<br>2. `print_hex(B)` in ra màn hình. |
| **`[5]`** | `Bi mat chung Alice nhan duoc:`<br>`0x...` | [`L42`](project_01_source/src/main.cpp#L42) & [`L52–L53`](project_01_source/src/main.cpp#L52-L53) | 1. Alice nhận $B$ của Bob, gọi `modular_exponentiation(B, a, p)` tính $s_A = B^a \bmod p = g^{ab} \bmod p$.<br>2. `print_hex(alice_secret)` in ra màn hình. |
| **`[6]`** | `Bi mat chung Bob nhan duoc:`<br>`0x...` | [`L43`](project_01_source/src/main.cpp#L43) & [`L54–L55`](project_01_source/src/main.cpp#L54-L55) | 1. Bob nhận $A$ của Alice, gọi `modular_exponentiation(A, b, p)` tính $s_B = A^b \bmod p = g^{ab} \bmod p$.<br>2. `print_hex(bob_secret)` in ra màn hình (khớp 100% với `[5]`). |
| **`[7]`** | `Xac minh trung khop (Alice == Bob): THANH CONG (TRUE)` | [`L57–L58`](project_01_source/src/main.cpp#L57-L58) | Gọi `operator==(alice_secret, bob_secret)` trong `u512.cpp` so từng toa `digits[0..7]`. Nếu khớp trả về `true`, toán tử `?:` chọn chuỗi `"THANH CONG (TRUE)"`. |
| **`[8]`** | `Thoi gian tinh 4 phep ExpMod: xx.xx ms` | [`L37–L45`](project_01_source/src/main.cpp#L37-L45) & [`L59`](project_01_source/src/main.cpp#L59) | `std::chrono::high_resolution_clock` đo tổng thời gian (`dh_ms`) của đúng **4 lần** gọi `modular_exponentiation` (`A`, `B`, `alice_secret`, `bob_secret`). |

---

## PHẦN 4: KIẾN THỨC CHUYÊN SÂU TRONG REPORT (`24127252-24127260_Report.pdf`)

> Phần này tổng hợp toàn bộ lý thuyết, số liệu Benchmark và hướng cải tiến đã viết trong Report — **rất hay bị thầy lật báo cáo ra hỏi trực tiếp**.

### 1. Bộ ba bài toán khó của Diffie-Hellman: DLP, CDH và DDH *(Report tr. 4 & tr. 10–11)*
- **Khái niệm chung:** Độ an toàn của Diffie-Hellman dựa trên việc có những phép toán **tính xuôi rất dễ nhưng tính ngược cực khó** (như pha sơn: trộn 2 màu dễ, tách ngược lại 2 màu gốc gần như bất khả thi).
- **DLP (Discrete Logarithm Problem — Bài toán Logarit rời rạc):** Biết $(p, g, A = g^a \bmod p)$, tìm lại số mũ bí mật $a$.
- **CDH (Computational Diffie-Hellman — Bài toán tính toán DH):** Biết $(p, g, A = g^a \bmod p, B = g^b \bmod p)$, tính khóa chung $g^{ab} \bmod p$ (mà không cần biết $a, b$).
- **DDH (Decisional Diffie-Hellman — Bài toán quyết định DH):** Biết $(p, g, g^a, g^b)$ và một giá trị $Z$, phân biệt xem $Z$ là khóa chung thật $g^{ab} \bmod p$ hay chỉ là một phần tử ngẫu nhiên $g^c \bmod p$.
- *Mối quan hệ độ khó:* Giải được DLP $\implies$ giải được CDH $\implies$ giải được DDH (tức DDH là giả thiết mạnh nhất để đảm bảo khóa chung trông ngẫu nhiên như khóa thật).

### 2. Hai điều kiện của CSPRNG & Phá LCG *(Report tr. 8–9)*
- **LCG (Linear Congruential Generator — Bộ sinh đồng dư tuyến tính):** Là thuật toán đằng sau hàm `rand()` của C++ ($X_{n+1} = (aX_n + c) \bmod m$). Vì công thức chỉ là phép nhân cộng tuyến tính đơn giản, lộ vài đầu ra là kẻ tấn công giải ngược được trạng thái.
- **CSPRNG (SHAKE-128 / Keccak Sponge)** phải thỏa 2 điều kiện:
  1. **Next-bit Unpredictability (Không thể đoán bit kế tiếp):** Biết $k$ bit đầu tiên, xác suất đoán đúng bit thứ $k+1$ vẫn chỉ là $1/2$ (hên xui như tung đồng xu).
  2. **Backtracking Resistance (Kháng truy ngược):** Kể cả khi lộ trạng thái/đầu ra ở hiện tại ($R_t, R_{t+1}, \dots$), kẻ tấn công vẫn không thể suy ngược lại các bit đã sinh trước đó ($R_0, \dots, R_{t-1}$).

### 3. Ứng dụng thực tế: TLS 1.3, DHE/ECDHE và Perfect Forward Secrecy (PFS) *(Report tr. 11)*
- **TLS 1.3 là gì?** Là giao thức bảo mật đứng sau chữ **`https://`** (ổ khóa xanh trên trình duyệt web).
- **PFS là gì?** Là tính chất **"Bảo mật chuyển tiếp hoàn hảo"**, đảm bảo **ngay cả khi khóa riêng dài hạn của máy chủ bị lộ trong tương lai**, kẻ tấn công vẫn không thể giải mã các gói tin đã nghe lén và lưu trữ trong quá khứ.
- **Cách hoạt động trong TLS 1.3 (RFC 8446) / SSH-2 / Signal:** Dùng biến thể tức thời (**DHE** = *Diffie-Hellman Ephemeral* / **ECDHE** = *Elliptic Curve DHE*) — mỗi phiên kết nối đều sinh cặp khóa bí mật tạm thời $(a, b)$ mới tinh, lập khóa phiên đối xứng (AES-GCM / ChaCha20) rồi **hủy ngay $(a, b)$** sau khi xong phiên.
- **Chống Man-in-the-Middle (MitM — Kẻ đứng giữa):** DH thuần không xác thực danh tính nên dễ bị Eve đứng giữa đóng giả hai đầu. Trong TLS 1.3, khóa công khai DH luôn được ký bằng **Chữ ký số** (RSA-PSS, ECDSA, Ed25519) kèm **Chứng chỉ số X.509** (giống như căn cước công dân điện tử của trang web).

### 4. Cách giải thích Bảng Benchmark thực nghiệm *(Report tr. 12–13)*
Nếu thầy mở trang 13 hỏi về các con số nhóm đo được:
- **Tỷ lệ lọc 50 số nguyên tố nhỏ = 97,21% (9.721 / 10.000 mẫu):** Chỉ có $100\% - 97,21\% = 2,79\%$ ứng viên lọt qua tầng lọc nhỏ để vào Miller-Rabin. Vì vậy nếu **không có bộ lọc**, số lần phải gọi Miller-Rabin sẽ nhiều gấp $100 / 2,79 \approx \mathbf{35,8\text{ lần}}$ (ước lượng mất > 10–30 phút thay vì **4,85 giây**).
- **1 phép cộng `uint512_t`:** `18,49 ms` cho 1.000.000 phép ($\approx 18,5\text{ ns}$/phép).
- **1 phép `mul_mod`:** `0,044 ms` $\cdot$ **1 phép `ExpMod`:** `27,23 ms` $\cdot$ **4 phép `ExpMod` trong DH:** `70,31 ms` ($\approx 0,07\text{ s}$).
- **1 lần `Miller-Rabin (k = 40)` trên Safe Prime $p$:** `1.156,63 ms` ($\approx 1,15\text{ s}$).

### 5. Hạn chế & 3 Hướng tối ưu mở rộng *(Report tr. 14)*
Nếu thầy hỏi *"Code nhóm em hiện tại còn hạn chế gì và muốn tăng tốc gấp 10–100 lần thì làm sao?"*, trả lời đúng 3 ý đã viết trong Report:
1. **Hạn chế hiện tại:**
   - `mul_mod` chạy theo từng bit nên `ExpMod` có độ phức tạp **$O(n^3)$** ($512 \times 512$ vòng lặp cho mỗi phép lũy thừa).
   - `mod_u512` duyệt cố định từ bit `511` xuống `0` thay vì tìm bit `1` cao nhất thực tế (MSB) của `x`.
   - Quá trình tìm Safe Prime mới chạy **đơn luồng (single-threaded)**.
2. **3 hướng cải tiến trong Report:**
   - **Word-level 64-bit + Karatsuba + Knuth Algorithm D:** Thay phép nhân từng bit bằng nhân theo từng word 64-bit kết hợp Karatsuba (giảm độ phức tạp nhân từ $O(n^2)$ xuống **$O(n^{1.585})$**).
   - **Nhân mô-đun Montgomery (Montgomery Multiplication):** Biến đổi số sang không gian Montgomery để loại bỏ hoàn toàn phép chia lấy dư tốn kém, chỉ còn dịch bit và cộng.
   - **Song song hóa & Chuyển sang ECDH:** Dùng đa luồng (`std::thread` / `OpenMP`) kiểm tra nhiều ứng viên $q$ cùng lúc; hoặc chuyển từ nhóm nhân $\mathbb{Z}_p^*$ sang **ECDH (Curve25519)** để đạt độ bảo mật tương đương RSA/DH 3072-bit chỉ với khóa **256-bit**.

---

## PHẦN 5: BỘ CÂU HỎI "TỦ" VẤN ĐÁP & BẮT BÀI THẦY (CHÉP CUỐI VỞ)

1. **Hỏi:** *Tại sao không dùng `rand()` của C++ mà phải dùng `fips202` (`SHAKE-128`)?*
   **Đáp:** `rand()` dùng thuật toán tuyến tính LCG, chỉ cần biết vài giá trị đầu ra là kẻ tấn công đoán được toàn bộ khóa bí mật $a, b$. Còn `fips202` là CSPRNG dựa trên hàm băm SHA-3/Keccak có tính không thể dự đoán bit tiếp theo (*Next-bit Unpredictability*).
2. **Hỏi:** *Tại sao phải sinh Safe Prime $p = 2q + 1$ thay vì số nguyên tố bình thường?*
   **Đáp:** Vì bậc của nhóm $\mathbb{Z}_p^*$ là $p - 1 = 2q$. Theo Định lý Lagrange *(tr. 55)*, mọi nhóm con chỉ có bậc trong `{1, 2, q, 2q}`, triệt tiêu hoàn toàn tấn công Pohlig-Hellman (chia nhỏ bài toán DLP trên các ước nguyên tố nhỏ).
3. **Hỏi:** *Tại sao trong `AddMod(x, y, p)` không viết `if (x + y >= p)`?*
   **Đáp:** Vì $x, y < p$ tiệm cận $2^{512}$, phép cộng `x + y` có thể bị tràn bit thứ 512 làm sai kết quả. Chuyển vế sang `x >= p - y` thì mọi số trung gian luôn nằm gọn dưới $p$.
4. **Hỏi:** *Tại sao sinh Safe Prime 512-bit lại nhanh (chỉ khoảng 1–5 giây, trong báo cáo đo 4,85 giây) thay vì treo hàng tiếng?*
   **Đáp:** Nhờ tầng lọc chia thử 50 số nguyên tố nhỏ bằng `mod_small` cho cả $q$ và $2q + 1$, loại bỏ tới **97,21%** hợp số (9.721 / 10.000 mẫu theo thực nghiệm trong báo cáo) ngay lập tức trước khi gọi thuật toán `Miller-Rabin` tốn kém, kết hợp biên dịch với cờ tối ưu `-O3`.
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
16. **Hỏi:** *Tại sao chọn phần tử sinh $g = 2$? Liệu $g = 2$ có chắc chắn sinh toàn bộ nhóm $\mathbb{Z}_p^*$ không?*
    **Đáp:** Với Safe Prime $p = 2q + 1$, cấp của $\mathbb{Z}_p^*$ là $2q$, nên mọi phần tử $g \neq \pm 1 \pmod p$ chỉ có thể sinh ra nhóm con cấp $q$ hoặc $2q$ (vì $2^2 = 4 \not\equiv 1 \pmod p$ khi $p > 5$). Dù $g = 2$ sinh nhóm con cấp $q$ (khi $2^q \equiv 1 \pmod p$) hay cấp $2q$, độ khó bài toán Logarit rời rạc (DLP) vẫn phụ thuộc vào ước nguyên tố lớn $q$ (511-bit), hoàn toàn an toàn và tính toán nhanh hơn.
17. **Hỏi:** *Trong `mod_u512(x, p)`, tại sao phải bắt `overflow_bit` và dùng phép bù hai `(~p + 1)`?*
    **Đáp:** Khi $p > 2^{511}$ (bit 511 bật), có lúc số dư `rem < p` nhưng khi dịch trái `rem << 1` để hạ bit tiếp theo, bit 511 bị đẩy vượt ngưỡng 512-bit (`overflow_bit == 1`). Nếu bỏ qua bit này, kết quả chia dư sẽ sai. Lúc đó giá trị thực của số dư là $2^{512} + \text{rem}$; muốn trừ đi $p$ mà không cần thanh ghi 513-bit, ta cộng phần bù hai $(2^{512} - p) = (\sim p + 1)$ để giữ toàn bộ phép tính nằm gọn trong 512-bit.
18. **Hỏi:** *Nếu thầy yêu cầu sửa code chạy ngay 256-bit hoặc mở rộng lên 1024-bit thì sửa ở đâu?*
    **Đáp:**
    - **Giảm xuống 256-bit (hoặc 128-bit):** Chỉ cần sửa hằng số `const size_t bit_size = 512;` trong `src/main.cpp` thành `256` rồi biên dịch lại.
    - **Nâng lên 1024-bit / 2048-bit:** Phải mở rộng mảng `uint64_t digits[8]` trong `u512.h` thành `digits[16]` (1024-bit) hoặc `digits[32]` (2048-bit), đồng thời cập nhật giới hạn các vòng lặp bit (`512` $\to$ `1024`/`2048`) và số lần gọi `prng_next_u64` (`8` $\to$ `16`/`32`).
19. **Hỏi:** *Tại sao trên Windows khi biên dịch bằng `g++` phải thêm `-lbcrypt`, còn trong `Makefile` trên Linux lại không có?*
    **Đáp:** Vì hàm `randombytes()` trong `lib/fips202/prng.cpp` dùng `#ifdef _WIN32` để gọi Win32 Cryptography API (`BCryptGenRandom`) nằm trong thư viện hệ thống `bcrypt.lib` của Windows, nên linker MinGW cần cờ `-lbcrypt`. Trên Linux, code gọi thẳng system call `getrandom()` của nhân Linux nên không cần link thêm thư viện ngoài.
20. **Hỏi:** *Trong `generate_private_key`, công thức `mod_u512(rand_val, p - 3) + 2` có bị lệch phân phối (modulo bias) không?*
    **Đáp:** Có nhưng cực kỳ nhỏ, không ảnh hưởng an toàn: vì `rand_val` có 512 bit ($2^{512}$) và $p > 2^{511}$, xác suất lệch (modulo bias) tối đa chỉ xấp xỉ $2^{-511}$, phân phối khóa riêng vẫn gần như đồng đều tuyệt đối trên $[2, p-2]$.
21. **Hỏi:** *Tại sao trong `is_prime_miller_rabin` lại tính `a = mod_u512(rand_val, n - 3) + 2`?*
    **Đáp:** Cơ sở thử $a$ trong Miller-Rabin phải thuộc $[2, n - 2]$ (vì $a = 1$ và $a = n - 1 \equiv -1$ luôn thỏa $a^{n-1} \equiv 1 \pmod n$ nên không phân biệt được hợp số). Lấy phần dư chia cho $(n - 3)$ cho giá trị trong $[0, n - 4]$, cộng thêm `2` ép chặt $a \in [2, n - 2]$.

### Bổ sung: Bộ câu hỏi "Bắt bài thầy" (Hay bị chỉ thẳng vào code/demo để hỏi)

#### Nhóm A — Bắt bài C++ & Chi tiết cài đặt (Kiểm tra xem có tự code không)
22. **Hỏi:** *Trong `operator+`, thầy thấy tham số là `const uint512_t &a, const uint512_t &b`. Từ khóa `const` khóa cứng giá trị lại rồi thì làm sao hàm cộng được?*
    **Đáp:** `const` chỉ khóa quyền **sửa trực tiếp lên `a` và `b`**, còn hàm vẫn **đọc** được `a.digits[i]` và `b.digits[i]` bình thường, rồi ghi tổng vào biến cục bộ mới `uint512_t res;` (không có `const`) để `return` ra ngoài. Dùng `const &` vừa tránh copy 64 bytes mỗi lần gọi hàm, vừa cho phép nối biểu thức tạm như `(a + b) + c`. Ngược lại, hàm nào cần sửa trực tiếp biến gốc như `set_bit(uint512_t &a, int i)` thì bỏ `const`.
23. **Hỏi:** *Tại sao vòng lặp trong `operator+` dùng `size_t i = 0`, còn trong `operator<`, `operator>>`, `mod_u512` lại phải đổi sang `int i = 7`?*
    **Đáp:** Vì `size_t` là kiểu **không dấu**. Nếu viết `for (size_t i = 7; i >= 0; i--)`, khi `i` giảm từ `0` xuống `-1`, nó bị tràn ngược (*underflow*) thành $2^{64} - 1 \ge 0$, khiến vòng lặp chạy **vô tận** và truy cập ngoài mảng gây sập chương trình! Nên mọi vòng lặp đếm ngược về `0` bắt buộc phải dùng kiểu có dấu `int`.
24. **Hỏi:** *Nếu máy không hỗ trợ `__uint128_t` (ví dụ biên dịch trên kiến trúc 32-bit hoặc MSVC), làm sao phát hiện bit nhớ `carry` khi cộng 2 số 64-bit?*
    **Đáp:** Tính trực tiếp trên `uint64_t`: `uint64_t sum = a.digits[i] + b.digits[i] + carry;`. Do tính chất tràn số học modulo $2^{64}$ của kiểu không dấu, nếu có tràn thì `sum` chắc chắn nhỏ hơn số hạng ban đầu: `carry = (sum < a.digits[i]) || (carry && sum == a.digits[i]);`.
25. **Hỏi:** *Trong `operator-`, thấy có dòng `if (a < b) return res;` (trả về `0`). Vậy phép trừ có bị sai toán học nếu $a < b$ không?*
    **Đáp:** `uint512_t` là kiểu số nguyên **không dấu** nên không thể biểu diễn số âm; nếu trừ tiếp khi $a < b$ sẽ bị underflow ra số gần $2^{512}$ rất nguy hiểm. Trả về `0` là cơ chế an toàn (*defensive*), đồng thời mọi hàm gọi phép trừ trong đồ án (`mod_u512`, `add_mod`) đều kiểm tra điều kiện $a \ge b$ trước khi trừ nên không bao giờ sai.
26. **Hỏi:** *Tại sao trong `random_u512_bits(ctx, bitsize, force_odd)` lại phải xóa hết các bit từ `bitsize` trở đi và ép bit `bitsize - 1` bằng `1`?*
    **Đáp:** Nếu không xóa bit phía trên, số sinh ra có thể vượt quá `bitsize` (ví dụ 512 bit thay vì 511 bit). Còn nếu không ép bit `bitsize - 1` lên `1`, xác suất sinh ra số toàn bit `0` ở đầu (ví dụ thực chất chỉ có 400 bit) sẽ làm giảm độ an toàn mật mã. Ép bit cao nhất bằng `1` và bit `0` bằng `1` đảm bảo số sinh ra luôn lẻ và nằm gọn trong $[2^{\text{bitsize}-1}, 2^{\text{bitsize}}-1]$.
27. **Hỏi:** *Trong `generate_safe_prime`, tại sao chỉ gọi `random_u512_bits(&ctx, bitsize - 1, true)` (511 bit cho `q`) mà không sinh đủ 512 bit?*
    **Đáp:** Vì $p = 2q + 1 = (q \ll 1) + 1$. Phép dịch trái 1 bit làm độ dài bit tăng thêm 1: từ `511` bit của $q$ nâng lên **đúng `512` bit** của $p$. Nếu $q$ đã 512 bit thì $2q + 1$ sẽ tràn sang bit thứ 513 và bị mất bit cao nhất trong `uint512_t`.

#### Nhóm B — Bắt bài Toán học & Mật mã (Thầy hỏi sâu từ giáo trình)
28. **Hỏi:** *Tại sao dùng `Miller-Rabin` là thuật toán xác suất mà không dùng thuật toán tất định (chắc chắn 100%) như chia thử tới $\sqrt{n}$ hay AKS?*
    **Đáp:** Chia thử tới $\sqrt{n} \approx 2^{256}$ phép chia là bất khả thi (mất hàng tỷ năm). Thuật toán AKS tuy đa thức nhưng hệ số hằng quá lớn nên cực kỳ chậm với số 512-bit. Trong khi đó `Miller-Rabin` với $k = 40$ chạy chỉ mất ~1 giây và xác suất sai $< 4^{-40} = 2^{-80}$ (nhỏ hơn cả xác suất phần cứng CPU bị lỗi bit ngẫu nhiên).
29. **Hỏi:** *Có bao giờ `Miller-Rabin` kết luận nhầm một **số nguyên tố thật** thành **hợp số** (false negative) không?*
    **Đáp:** **Không bao giờ!** Nếu $n$ là số nguyên tố thật, nó luôn vượt qua 100% các vòng thử với mọi cơ sở $a \in [2, n-2]$. Miller-Rabin chỉ có khả năng sai một chiều (*one-sided error*): cực hiếm khi một hợp số lọt qua thành nguyên tố (*false positive*, xác suất $\le 4^{-k}$).
30. **Hỏi:** *Nếu Eve biết $p, g, A, B$, sao Eve không dùng thuật toán giải Logarit rời rạc tổng quát như Baby-Step Giant-Step (BSGS) hay Pollard's Rho để tìm $a$?*
    **Đáp:** Vì nhóm con sinh bởi $g$ có bậc là số nguyên tố lớn $q \approx 2^{511}$. Cả BSGS và Pollard's Rho đều có độ phức tạp $O(\sqrt{q}) \approx 2^{255.5}$ phép tính và bộ nhớ khổng lồ, vượt xa khả năng tính toán của mọi siêu máy tính hiện tại.
31. **Hỏi:** *Độ phức tạp thời gian của `add_mod`, `mul_mod`, `modular_exponentiation` theo số bit $n$ là bao nhiêu?*
    **Đáp:** `operator+`, `operator-` và `add_mod` duyệt qua $n$-bit (8 word 64-bit) nên tốn $O(n)$ theo bit (hoặc $O(1)$ với kích thước cố định 512-bit). `mul_mod` lặp $n$ bit và mỗi bước gọi `add_mod`, nên tốn **$O(n^2)$** thao tác bit. `modular_exponentiation` lặp $n$ bit số mũ và mỗi bước gọi `mul_mod`, nên tốn **$O(n^3)$** thao tác bit.
32. **Hỏi:** *Nếu đổi tham số công khai $g = 2$ thành $g = 1$ hoặc $g = p - 1$ thì giao thức Diffie-Hellman có sao không?*
    **Đáp:** Phá sản hoàn toàn! Nếu $g = 1$ thì $A = 1^a \equiv 1$, $B = 1^b \equiv 1$, khóa chung lúc nào cũng là `1`. Nếu $g = p - 1 \equiv -1 \pmod p$ thì $A, B$ chỉ nhận 2 giá trị là `1` (nếu mũ chẵn) hoặc `p - 1` (nếu mũ lẻ), kẻ nghe lén Eve nhìn $A, B$ là suy ra ngay khóa chung thuộc `{1, p - 1}`.

#### Nhóm C — Bắt bài Báo cáo, Demo & Live Coding (Thầy yêu cầu làm tại chỗ)
33. **Hỏi:** *Thầy bảo: "Em mở code sửa cho chạy thử 128-bit cho nhanh và in luôn khóa bí mật $a, b$ ra màn hình kiểm tra xem có nằm trong $[2, p-2]$ không?"*
    **Đáp:** Mở [main.cpp](project_01_source/src/main.cpp): sửa `const size_t bit_size = 512;` thành `128`, thêm `print_hex(a); print_hex(b);` ngay sau khi sinh $a, b$, rồi chạy lại lệnh `g++ ... && .\bin\dh.exe` trong PowerShell (chỉ mất < 0.1 giây).
34. **Hỏi:** *Làm sao chứng minh chương trình không phải hardcode sẵn một số $p$ và ép `alice_secret == bob_secret`?*
    **Đáp:** Chạy live `.\bin\dh.exe` 2 lần liên tiếp ngay trước mặt thầy: mỗi lần sẽ sinh ra một Safe Prime $p$ hoàn toàn khác nhau, $A, B$ khác nhau và `shared_secret` khác nhau, vì `randombytes()` lấy 32 bytes entropy mới từ hệ điều hành ở mỗi lần chạy.
35. **Hỏi:** *Phân công 2 thành viên trong nhóm làm những phần nào? Trong `Makefile` có gì khác lệnh chạy trên Windows?*
    **Đáp:**
    - **Nguyễn Khánh Toàn (24127252):** Phụ trách lõi số lớn `uint512_t` (`u512.h`, `u512.cpp`), bộ phép toán mô-đun chống tràn (`mod_u512`, `add_mod`, `mul_mod`), tích hợp CSPRNG (`fips202`) và viết Mục 1, 3, 6.1 trong Report.
    - **Phạm Nguyễn Thanh Tùng (24127260):** Phụ trách `modular_exponentiation`, thuật toán `Miller-Rabin`, tối ưu `generate_safe_prime`, luồng giao thức DH (`main.cpp`) và viết Mục 2, 4, 5, 6.2 trong Report. *(Lưu ý: cả 2 thành viên đều phải nắm toàn bộ code để trả lời bất kỳ câu nào của thầy).*
    - **Khác biệt `Makefile`:** Trên Linux/WSL, `Makefile` bật thêm cờ kiểm tra nghiêm ngặt `-Wpedantic -Wvla -Wredundant-decls` và dùng `getrandom()` nên không cần cờ `-lbcrypt` như trên Windows.
