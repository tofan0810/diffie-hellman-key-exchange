# KẾ HOẠCH PHÂN CHIA CÔNG VIỆC ĐỒ ÁN 1: DIFFIE-HELLMAN KEY EXCHANGE
**Môn học:** Nhập môn Mã hóa Mật mã  
**Học kỳ:** 2026 - 2027  
**Quy cách nộp bài:** `<24127252-24127260>.zip`  
- Thư mục mã nguồn: `project_01_source`
- Thư mục báo cáo: `project_01_report` (chứa file `.pdf`)

---

## 👥 THÔNG TIN THÀNH VIÊN & VAI TRÒ CHÍNH

| STT | Họ và Tên | MSSV | Vai trò chính | Trách nhiệm cốt lõi |
| :---: | :--- | :---: | :--- | :--- |
| **1** | **Nguyễn Khánh Toàn** | **24127252** | **BigInt Engine & Crypto Infrastructure** | Xây dựng lõi thư viện số lớn (BigInt $\ge$ 512-bit), các phép toán modulo cơ bản, cơ chế nhập/xuất và tích hợp bộ sinh số ngẫu nhiên CSPRNG. |
| **2** | **Phạm Nguyễn Thanh Tùng** | **24127260** | **Crypto Protocols & Core Algorithms** | Cài đặt thuật toán lũy thừa nhanh mô-đun, thuật toán kiểm tra Miller-Rabin, sinh số nguyên tố an toàn (Safe Prime) và kịch bản trao đổi khóa Diffie-Hellman. |

---

## 📌 BẢNG PHÂN CHIA NHIỆM VỤ CHI TIẾT

### 1. Thành viên 1: Nguyễn Khánh Toàn (24127252)

#### A. Nhiệm vụ Lập trình (Code & Unit Test)
* [ ] **Cấu trúc dữ liệu số lớn:**
  * Hiện thực cấu trúc `uint512_t` (mảng 8 phần tử `uint64_t digits[8]`).
  * Hiện thực cấu trúc tích tạm `uint1024_t` (chống tràn số khi thực hiện phép nhân 512-bit $\times$ 512-bit).
* [ ] **Tập toán tử cơ bản:**
  * Toán tử so sánh: `==`, `!=`, `<`, `>`, `<=`, `>=`.
  * Phép cộng (`+`), trừ (`-`) có xử lý nhớ (carry) và mượn (borrow).
  * Phép dịch bit trái/phải (`<<`, `>>`) và kiểm tra bit chẵn lẻ / bit thứ $i$.
* [ ] **Phép toán số học nâng cao:**
  * Phép nhân 2 số lớn: $512 \times 512 \to 1024$ bit (thuật toán Schoolbook Multiplication).
  * Phép chia lấy phần dư: `a / b` và `a % b` (Binary Long Division hoặc Knuth Algorithm D).
  * Các hàm đồng dư: `AddMod(x, y, p)`, `SubMod(x, y, p)`, `MultMod(x, y, p)`.
* [ ] **Tiện ích & Tích hợp PRNG:**
  * Hàm xuất/nhập số lớn dưới dạng chuỗi Hexadecimal và Dec (phục vụ in log và debug).
  * Đóng gói bộ sinh số ngẫu nhiên Keccak/SHAKE (từ thư viện mẫu `fips202`) để sinh ngẫu nhiên số lớn 512-bit an toàn mật mã (CSPRNG).

#### B. Nhiệm vụ Báo cáo (Report PDF)
* [ ] Viết **Mục 1**: Hệ thống xử lý số lớn (Cấu trúc dữ liệu, biểu diễn mảng bit/word, cách hoạt động của phép cộng, trừ, nhân, chia dư).
* [ ] Viết **Mục 3 (Điểm cộng)**: Nghiên cứu về tính ngẫu nhiên trong mật mã học, phân biệt PRNG thông thường và CSPRNG, cách xây dựng hàm sinh số ngẫu nhiên an toàn trên máy tính *(tham khảo Giáo trình trang 107 – 108)*.
* [ ] Viết **Mục 6.1**: Phân tích ưu/nhược điểm và độ phức tạp tính toán của thư viện BigInt tự xây dựng.

---

### 2. Thành viên 2: Phạm Nguyễn Thanh Tùng (24127260)

#### A. Nhiệm vụ Lập trình (Code & Core Crypto)
* [ ] **Lũy thừa nhanh mô-đun (`modular_exponentiation`):**
  * Cài đặt thuật toán bình phương và nhân liên tiếp (*Square-and-Multiply / Binary Exponentiation*) tính $(base^{exp}) \pmod{mod}$ *(tham khảo Giáo trình trang 38 – 40)*.
* [ ] **Thuật toán kiểm tra số nguyên tố Miller-Rabin:**
  * Phân rã $p - 1 = 2^r \cdot m$ với $m$ lẻ.
  * Cài đặt hàm kiểm tra xác suất Miller-Rabin với số vòng lặp an toàn ($k \ge 40$) *(tham khảo Giáo trình trang 45 – 46)*.
* [ ] **Sinh số nguyên tố an toàn (`generate_safe_prime`):**
  * Tối ưu hóa sàng lọc chia thử với danh sách số nguyên tố nhỏ (2, 3, 5, 7, 11...) để loại bỏ nhanh hợp số trước khi gọi Miller-Rabin.
  * Sinh số nguyên tố an toàn: Sinh ngẫu nhiên $q \to$ kiểm tra $q$ nguyên tố $\to$ kiểm tra $p = 2q + 1$ nguyên tố.
* [ ] **Sinh khóa riêng & Giao thức Diffie-Hellman:**
  * Cài đặt `generate_private_key(p)`: sinh số ngẫu nhiên trong khoảng $[2, p - 2]$.
  * Chọn phần tử sinh $g$ (khuyến nghị $g = 2$).
  * Hoàn thiện hàm `main()` mô phỏng giao thức:
    * Alice tính $A = g^a \pmod p$, Bob tính $B = g^b \pmod p$.
    * Trao đổi khóa công khai và tính bí mật chung: $s_{Alice} = B^a \pmod p$, $s_{Bob} = A^b \pmod p$.
    * Xác minh và in kết quả $s_{Alice} == s_{Bob}$.

#### B. Nhiệm vụ Báo cáo (Report PDF)
* [ ] Viết **Mục 2**: Cơ sở lý thuyết của các thuật toán kiểm tra tính nguyên tố (Fermat nhỏ, Miller-Rabin, cơ chế xác suất).
* [ ] Viết **Mục 4**: Trao đổi khóa Diffie-Hellman (Bài toán Logarit rời rạc DLP, giả thiết DDH và khảo sát 1 ứng dụng thực tế: TLS 1.3, SSH hoặc Signal).
* [ ] Viết **Mục 5**: Hướng dẫn sử dụng chương trình, cách biên dịch (Makefile), cách tinh chỉnh kích thước bit (512, 1024 bit).
* [ ] Viết **Mục 6.2**: Đánh giá hiệu năng sinh Safe Prime và các hướng tối ưu hóa (như áp dụng nhân Montgomery hoặc thuật toán Karatsuba).

---

## 📅 KẾ HOẠCH & MỐC THỜI GIAN THỰC HIỆN (TIMELINE 2 TUẦN)

```
Tuần 1: Nền tảng BigInt & Thuật toán cơ sở
├── Ngày 01 - 04: [Toàn] Xây dựng uint512_t (+, -, *, dịch bit, in hex/dec).
│                 [Tùng] Prototype thuật toán Square-and-Multiply & Miller-Rabin trên số nhỏ/Python.
└── Ngày 05 - 07: [Toàn] Hoàn thiện phép chia dư (%) - chìa khóa cho modular arithmetic.
                  [Tùng] Tích hợp modular_exponentiation vào uint512_t của Toàn.

Tuần 2: Mật mã học, Tích hợp & Hoàn thiện Báo cáo
├── Ngày 08 - 10: [Tùng] Viết Miller-Rabin và chạy sinh Safe Prime 512-bit; hoàn thiện luồng DH.
│                 [Toàn] Hỗ trợ debug, tối ưu sàng số nguyên tố nhỏ để tăng tốc độ sinh prime.
├── Ngày 11 - 12: Hai thành viên cùng chạy benchmark, kiểm tra tính đúng đắn với nhiều bộ test.
└── Ngày 13 - 14: Ghép nội dung báo cáo PDF, rà soát C++14 compliance, đóng gói file ZIP:
                  24127252-24127260.zip
```

---

## 📂 QUY ĐỊNH CẤU TRÚC THƯ MỤC NỘP BÀI

```text
24127252-24127260.zip
├── project_01_source/
│   ├── Makefile
│   ├── README.md
│   ├── main.cpp
│   ├── u512.h / u512.cpp
│   ├── dh.h / dh.cpp
│   └── lib/ (fips202 CSPRNG)
└── project_01_report/
    └── 24127252-24127260_Report.pdf
```

