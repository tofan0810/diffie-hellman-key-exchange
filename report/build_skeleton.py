import sys
import os
import copy
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn

sys.path.append(r'C:\Users\LENOVO\.agents\skills\docx-report-formatter\scripts')
from report_injector import make_toc_item_element, add_bookmark_to_paragraph
from enforce_styling import enforce_document_styling

TEMPLATE_PATH = r'C:\Users\LENOVO\.agents\skills\docx-report-formatter\templates\FORMAT MẪU.docx'
OUTPUT_DIR = r'D:\Downloads\2026-27\NHAP MON MA HOA MAT MA\ĐỒ ÁN 1\report'
OUTPUT_FILE_1 = os.path.join(OUTPUT_DIR, '24127252-24127260_Report.docx')
OUTPUT_FILE_2 = os.path.join(OUTPUT_DIR, 'BAO_CAO_DO_AN_1_DIFFIE_HELLMAN.docx')

def create_source_document():
    doc = docx.Document()
    
    # Hàm tiện ích thêm tiêu đề cấp 1
    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    # Hàm tiện ích thêm tiêu đề cấp 2
    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    # Hàm tiện ích thêm đoạn văn bản thường
    def add_body(text, italic=False, bold=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0, 0, 0)
        return p

    # Khung ghi chú / placeholder cho sinh viên
    def add_guidance_box(title, instructions):
        t = doc.add_table(rows=1, cols=1)
        cell = t.cell(0, 0)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r_title = p.add_run(f"📌 GỢI Ý & HƯỚNG DẪN VIẾT MỤC: {title}\n")
        r_title.bold = True
        r_title.font.name = 'Times New Roman'
        r_title.font.size = Pt(13)
        r_title.font.color.rgb = RGBColor(0, 0, 0)
        
        for inst in instructions:
            r_item = p.add_run(f"• {inst}\n")
            r_item.italic = True
            r_item.font.name = 'Times New Roman'
            r_item.font.size = Pt(13)
            r_item.font.color.rgb = RGBColor(0, 0, 0)
        doc.add_paragraph() # khoảng cách sau bảng

    # Khung dán ảnh minh chứng (Terminal / Sơ đồ)
    def add_image_placeholder(caption):
        t = doc.add_table(rows=1, cols=1)
        cell = t.cell(0, 0)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run("[DÁN HÌNH ẢNH MINH CHỨNG / TERMINAL OUTPUT TẠI ĐÂY]\n")
        r.italic = True
        r.bold = True
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run(f"Hình: {caption}")
        r_cap.italic = True
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(13)

    # --- DANH MỤC THUẬT NGỮ & TỪ VIẾT TẮT ---
    add_h1("DANH MỤC TỪ VIẾT TẮT & THUẬT NGỮ")
    table_abbrev = doc.add_table(rows=1, cols=3)
    hdr_cells = table_abbrev.rows[0].cells
    hdr_cells[0].text = "Thuật ngữ"
    hdr_cells[1].text = "Tên tiếng Anh đầy đủ"
    hdr_cells[2].text = "Ý nghĩa trong đồ án"
    
    abbrevs = [
        ("BigInt", "Big Integer", "Kiểu dữ liệu số nguyên lớn kích thước tùy biến (>= 512 bit)"),
        ("DLP", "Discrete Logarithm Problem", "Bài toán Logarit rời rạc - nền tảng độ khó của Diffie-Hellman"),
        ("CDH", "Computational Diffie-Hellman", "Giả thiết Diffie-Hellman tính toán (tính g^(ab) khi biết g^a, g^b)"),
        ("DDH", "Decisional Diffie-Hellman", "Giả thiết Diffie-Hellman quyết định (phân biệt g^(ab) với số ngẫu nhiên)"),
        ("CSPRNG", "Cryptographically Secure PRNG", "Bộ sinh số giả ngẫu nhiên an toàn mật mã"),
        ("XOF", "eXtendable-Output Function", "Hàm đầu ra mở rộng (chuẩn Keccak / SHAKE FIPS 202)"),
        ("Safe Prime", "Safe Prime", "Số nguyên tố an toàn p có dạng p = 2q + 1 với q cũng là số nguyên tố"),
        ("LSW / MSW", "Least/Most Significant Word", "Từ có trọng số thấp nhất / cao nhất trong mảng biểu diễn số lớn"),
        ("PFS", "Perfect Forward Secrecy", "Tính bảo mật chuyển tiếp hoàn hảo trong các giao thức TLS / SSH")
    ]
    for abb, eng, desc in abbrevs:
        row_cells = table_abbrev.add_row().cells
        row_cells[0].text = abb
        row_cells[1].text = eng
        row_cells[2].text = desc
    doc.add_paragraph()

    # ==========================================
    # PHẦN 1: HỆ THỐNG XỬ LÝ SỐ LỚN
    # ==========================================
    add_h1("PHẦN 1: HỆ THỐNG XỬ LÝ SỐ LỚN (BIGINT 512-BIT)")
    
    add_h2("1.1. Cấu trúc dữ liệu và biểu diễn bộ nhớ")
    add_guidance_box("1.1. Cấu trúc dữ liệu uint512_t", [
        "Mô tả chi tiết cấu trúc struct uint512_t { uint64_t digits[8]; };",
        "Giải thích vì sao dùng mảng 8 phần tử 64-bit để lưu số 512-bit (8 x 64 = 512 bit).",
        "Quy ước thứ tự từ (Endianness): digits[0] là LSW (2^0 đến 2^63), digits[7] là MSW (2^448 đến 2^511).",
        "Công thức đa thức toán học: X = tổng (digits[i] * 2^(64*i))."
    ])
    add_body("[Sinh viên điền nội dung chi tiết phân tích cấu trúc uint512_t tại đây...]")

    add_h2("1.2. Cơ chế thực thi các toán tử cơ bản")
    add_guidance_box("1.2. Các toán tử so sánh, cộng, trừ, dịch bit", [
        "Toán tử so sánh (==, !=, <, >, <=, >=): Duyệt từ digits[7] về digits[0].",
        "Phép cộng (+): Cơ chế nhận biết cờ nhớ (Carry bit) bằng kiểm tra tràn số hoặc dùng kiểu mở rộng __uint128_t.",
        "Phép trừ (-): Cơ chế mượn (Borrow bit) và bẫy underflow (đảm bảo A >= B).",
        "Phép dịch bit (<<, >>): Chuyển bit 63 của digits[i] sang bit 0 của digits[i+1].",
        "Hàm trích xuất bit thứ i: digits[i / 64] & (1ULL << (i % 64)).",
        "Hàm in chuỗi Hex / Dec: Chú ý đệm số 0 ở đầu (leading zeros) cho từng word."
    ])
    add_body("[Sinh viên trình bày mã nguồn giải thích toán tử cộng, trừ, so sánh tại đây...]")

    add_h2("1.3. Bộ phép toán đồng dư chống tràn (Non-Overflow Modular Arithmetic)")
    add_guidance_box("1.3. Các phép toán Modulo theo mã giả của Thầy", [
        "Phép chia dư nhị phân mod(x, y): Giải thuật dịch bit và trừ tuần tự, đảm bảo không tràn 512-bit.",
        "Phép cộng mô-đun AddMod(x, y, p): Giải thích vì sao dùng điều kiện 'if x >= p - y' thay vì 'if x + y >= p' (bẫy tràn bit thứ 512).",
        "Phép nhân mô-đun MultMod(x, y, p): Thuật toán Binary Add-and-Shift kết hợp AddMod, không cần bộ nhớ tạm 1024-bit.",
        "Phép lũy thừa mô-đun ExpMod(x, y, p): Thuật toán Square-and-Multiply (Binary Exponentiation)."
    ])
    add_body("[Sinh viên trình bày cơ chế toán học và mã nguồn của 4 hàm modulo tại đây...]")
    add_image_placeholder("Minh họa luồng hoạt động của phép nhân nhị phân MultMod và bình phương liên tiếp ExpMod")

    # ==========================================
    # PHẦN 2: THUẬT TOÁN KIỂM TRA SỐ NGUYÊN TỐ & SINH SAFE PRIME
    # ==========================================
    add_h1("PHẦN 2: THUẬT TOÁN KIỂM TRA SỐ NGUYÊN TỐ & SINH SAFE PRIME")

    add_h2("2.1. Cơ sở lý thuyết số học")
    add_guidance_box("2.1. Định lý Fermat nhỏ & Bổ đề số nguyên tố", [
        "Phát biểu Định lý Fermat nhỏ: a^(p-1) = 1 (mod p) với p nguyên tố.",
        "Hạn chế của phép thử Fermat: Sự tồn tại của số giả nguyên tố Carmichael (ví dụ: 561).",
        "Bổ đề căn bậc hai của 1 modulo p: x^2 = 1 (mod p) chỉ có đúng 2 nghiệm x = 1 hoặc x = p - 1 khi p là số nguyên tố."
    ])
    add_body("[Sinh viên viết nội dung cơ sở lý thuyết tại đây...]")

    add_h2("2.2. Thuật toán kiểm tra xác suất Miller-Rabin")
    add_guidance_box("2.2. Chi tiết giải thuật Miller-Rabin", [
        "Bước 1: Phân rã p - 1 = 2^r * m với m lẻ.",
        "Bước 2: Chọn ngẫu nhiên cơ sở a trong đoạn [2, p - 2].",
        "Bước 3: Tính x = a^m (mod p). Nếu x == 1 hoặc x == p - 1 thì đỗ vòng này.",
        "Bước 4: Bình phương liên tiếp r - 1 lần. Nếu gặp x == p - 1 thì đỗ vòng. Nếu gặp x == 1 trước khi gặp p - 1 thì chắc chắn là hợp số.",
        "Đánh giá xác suất: Chạy k = 40 vòng lặp, xác suất sai số tối đa là 4^(-40) < 10^(-24)."
    ])
    add_body("[Sinh viên phân tích mã nguồn giải thuật Miller-Rabin tại đây...]")

    add_h2("2.3. Sinh số nguyên tố an toàn (Safe Prime) và kỹ thuật tăng tốc")
    add_guidance_box("2.3. Safe Prime & Bộ lọc sàng số nguyên tố nhỏ", [
        "Định nghĩa Safe Prime: p = 2q + 1 với cả p và q đều là số nguyên tố (q là Sophie Germain Prime).",
        "Tại sao kiểm tra trực tiếp Miller-Rabin rất chậm? Do phép lũy thừa số lớn 512-bit tốn nhiều tài nguyên.",
        "Giải pháp tối ưu hóa bắt buộc: Sàng lọc chia thử (Trial Division Pre-filter) với mảng 100-300 số nguyên tố nhỏ.",
        "Loại bỏ ngay các ứng viên chia hết cho 3, 5, 7, 11... trước khi gọi Miller-Rabin."
    ])
    add_body("[Sinh viên trình bày giải thuật generate_safe_prime và bảng số nguyên tố nhỏ tại đây...]")

    # ==========================================
    # PHẦN 3: TÍNH NGẪU NHIÊN TRONG MẬT MÃ HỌC & CSPRNG (ĐIỂM CỘNG)
    # ==========================================
    add_h1("PHẦN 3: TÍNH NGẪU NHIÊN TRONG MẬT MÃ HỌC & CSPRNG (ĐIỂM CỘNG)")

    add_h2("3.1. Phân biệt PRNG thông thường và CSPRNG")
    add_guidance_box("3.1. Phân tích tính ngẫu nhiên", [
        "Vì sao hàm rand() của C/C++ là thảm họa bảo mật? Mô hình tuyến tính LCG dễ bị giải ngược trạng thái nội bộ.",
        "Tiêu chuẩn an toàn của CSPRNG: Khái niệm Next-bit Unpredictability.",
        "Hậu quả nếu số ngẫu nhiên bị dự đoán: Khóa riêng Diffie-Hellman bị lộ, bảo mật sụp đổ hoàn toàn."
    ])
    add_body("[Sinh viên phân tích lý thuyết trang 107-108 giáo trình tại đây...]")

    add_h2("3.2. Cơ chế xây dựng bộ sinh số ngẫu nhiên an toàn (FIPS 202 Keccak/SHAKE)")
    add_guidance_box("3.2. Thư viện CSPRNG fips202", [
        "Nguồn entropy: std::random_device, high_resolution_clock.",
        "Cơ chế Sponge Construction của hàm Keccak/SHAKE (giai đoạn Absorbing và Squeezing).",
        "Cách dùng hàm XOF để sinh chuỗi ngẫu nhiên 64 byte (512 bit) đưa vào uint512_t."
    ])
    add_body("[Sinh viên mô tả cấu trúc tích hợp thư viện fips202 tại đây...]")

    add_h2("3.3. Thuật toán sinh khóa riêng trong khoảng [2, p - 2]")
    add_guidance_box("3.3. Hàm generate_private_key", [
        "Trình bày giải thuật sinh số ngẫu nhiên và chuẩn hóa vào khoảng [2, p - 2].",
        "Phân tích cách triệt tiêu Modulo Bias để khóa phân phối đều."
    ])
    add_body("[Sinh viên trình bày code hàm generate_private_key tại đây...]")

    # ==========================================
    # PHẦN 4: GIAO THỨC TRAO ĐỔI KHÓA DIFFIE-HELLMAN & ỨNG DỤNG THỰC TẾ
    # ==========================================
    add_h1("PHẦN 4: GIAO THỨC TRAO ĐỔI KHÓA DIFFIE-HELLMAN & ỨNG DỤNG THỰC TẾ")

    add_h2("4.1. Cơ chế toán học và luồng trao đổi khóa Diffie-Hellman")
    add_guidance_box("4.1. Luồng giao thức DH", [
        "Các tham số công khai: Số nguyên tố an toàn p, phần tử sinh g (g = 2).",
        "Alice sinh khóa riêng a, tính khóa công khai A = g^a (mod p).",
        "Bob sinh khóa riêng b, tính khóa công khai B = g^b (mod p).",
        "Alice tính s_Alice = B^a (mod p); Bob tính s_Bob = A^b (mod p).",
        "Chứng minh toán học: s_Alice = s_Bob = g^(ab) (mod p)."
    ])
    add_body("[Sinh viên trình bày sơ đồ và các bước toán học tại đây...]")
    add_image_placeholder("Sơ đồ luồng trao đổi bản tin Diffie-Hellman giữa Alice và Bob")

    add_h2("4.2. Bài toán Logarit rời rạc (DLP) và vai trò của Safe Prime")
    add_guidance_box("4.2. Độ an toàn của DH", [
        "Bài toán Logarit rời rạc (DLP): Cho g, p và g^a (mod p), cực kỳ khó để tìm lại a.",
        "Các giả thiết liên quan: Computational Diffie-Hellman (CDH) và Decisional Diffie-Hellman (DDH).",
        "Tại sao phải dùng Safe Prime p = 2q + 1? Cấp của nhóm Z*_p là p - 1 = 2q. Chỉ có các ước là 1, 2, q, 2q.",
        "Ngăn chặn hoàn toàn thuật toán tấn công Pohlig-Hellman trên các nhóm có cấp trơn."
    ])
    add_body("[Sinh viên phân tích toán học độ phức tạp và tấn công Pohlig-Hellman tại đây...]")

    add_h2("4.3. Ứng dụng thực tế: Giao thức TLS 1.3 và Perfect Forward Secrecy (PFS)")
    add_guidance_box("4.3. Ứng dụng thực tiễn trong mạng máy tính", [
        "Khảo sát cách giao thức TLS 1.3 (HTTPS) dùng biến thể Diffie-Hellman Ephemeral (DHE / ECDHE).",
        "Khái niệm Perfect Forward Secrecy (PFS): Bảo vệ phiên truyền dữ liệu trong quá khứ ngay cả khi khóa bí mật máy chủ bị lộ.",
        "Điểm yếu thiếu xác thực của DH gốc và giải pháp kết hợp Chữ ký số (Digital Signature / Chứng chỉ số X.509) để chống tấn công Kẻ đứng giữa (Man-in-the-Middle)."
    ])
    add_body("[Sinh viên trình bày phân tích giao thức TLS 1.3 tại đây...]")

    # ==========================================
    # PHẦN 5: HƯỚNG DẪN CÀI ĐẶT & THỰC THI CHƯƠNG TRÌNH
    # ==========================================
    add_h1("PHẦN 5: HƯỚNG DẪN CÀI ĐẶT & THỰC THI CHƯƠNG TRÌNH")

    add_h2("5.1. Cấu trúc thư mục mã nguồn và môi trường thực thi")
    add_guidance_box("5.1. Cấu trúc thư mục", [
        "Mô tả cấu trúc cây thư mục: project_01_source (Makefile, README.md, main.cpp, u512.h/cpp, dh.h/cpp, lib/fips202).",
        "Môi trường biên dịch: Trình biên dịch g++ hoặc clang++ hỗ trợ chuẩn C++14."
    ])
    add_body("[Sinh viên mô tả chi tiết cây thư mục tại đây...]")

    add_h2("5.2. Hướng dẫn biên dịch bằng Makefile và chạy chương trình")
    add_guidance_box("5.2. Các câu lệnh biên dịch", [
        "Lệnh make hoặc make all để biên dịch.",
        "Lệnh make clean để xóa các file rác / object file.",
        "Lệnh chạy file thực thi: ./dh_test (hoặc ./dh.exe trên Windows)."
    ])
    add_body("[Sinh viên đưa cú pháp và log chạy Makefile tại đây...]")
    add_image_placeholder("Ảnh chụp màn hình quá trình biên dịch make và kết quả chạy chương trình")

    add_h2("5.3. Hướng dẫn tùy biến tham số")
    add_guidance_box("5.3. Tinh chỉnh cấu hình", [
        "Cách điều chỉnh bit_size (ví dụ: 128 bit, 256 bit, 512 bit, 1024 bit).",
        "Cách thay đổi phần tử sinh g và số vòng lặp k của thuật toán Miller-Rabin."
    ])
    add_body("[Sinh viên hướng dẫn các vị trí hằng số cần sửa trong code tại đây...]")

    # ==========================================
    # PHẦN 6: TỰ ĐÁNH GIÁ, KẾT QUẢ THỰC NGHIỆM & HƯỚNG CẢI TIẾN
    # ==========================================
    add_h1("PHẦN 6: TỰ ĐÁNH GIÁ, KẾT QUẢ THỰC NGHIỆM & HƯỚNG CẢI TIẾN")

    add_h2("6.1. Bảng kết quả thực nghiệm và đo đạc thời gian (Benchmark)")
    add_guidance_box("6.1. Số liệu thực nghiệm", [
        "Đo đạc thời gian thực hiện các phép toán trên cấu hình máy thử nghiệm (CPU, RAM, OS).",
        "Điền số liệu vào bảng dưới đây."
    ])
    
    table_bench = doc.add_table(rows=1, cols=4)
    b_cells = table_bench.rows[0].cells
    b_cells[0].text = "Phép toán / Thuật toán"
    b_cells[1].text = "Kích thước bit"
    b_cells[2].text = "Thời gian thực thi (ms)"
    b_cells[3].text = "Ghi chú & Đánh giá"
    
    bench_data = [
        ("Phép cộng uint512_t (+)", "512 bit", "[Điền số ms]", "Trung bình 1.000.000 lần chạy"),
        ("Phép nhân mô-đun (MultMod)", "512 bit", "[Điền số ms]", "Binary Add-and-Shift"),
        ("Lũy thừa mô-đun (ExpMod)", "512 bit", "[Điền số ms]", "Square-and-Multiply (512 vòng)"),
        ("Kiểm tra Miller-Rabin (k = 40)", "512 bit", "[Điền số ms]", "Độ tin cậy xác suất cao"),
        ("Sinh Safe Prime (chưa có sàng lọc)", "512 bit", "[Điền số giây/phút]", "Chậm do gọi Miller-Rabin liên tục"),
        ("Sinh Safe Prime (có sàng lọc nhỏ)", "512 bit", "[Điền số giây]", "Tốc độ cải thiện rõ rệt (> 85%)"),
        ("Toàn bộ quy trình trao đổi khóa DH", "512 bit", "[Điền số ms]", "Alice & Bob hoàn tất bí mật chung")
    ]
    for op, sz, tm, note in bench_data:
        r_cells = table_bench.add_row().cells
        r_cells[0].text = op
        r_cells[1].text = sz
        r_cells[2].text = tm
        r_cells[3].text = note
    doc.add_paragraph()

    add_h2("6.2. Phân tích ưu điểm và hạn chế của chương trình")
    add_guidance_box("6.2. Tự đánh giá ưu nhược điểm", [
        "Ưu điểm: Bộ số lớn tự xây dựng gọn nhẹ, thuật toán modulo không gây tràn bit, đáp ứng nghiêm ngặt C++14, có sàng lọc tăng tốc.",
        "Hạn chế: Phép nhân nhị phân MultMod có độ phức tạp O(n^2), chưa áp dụng các kỹ thuật tăng tốc phần cứng cao cấp."
    ])
    add_body("[Sinh viên phân tích ưu nhược điểm tại đây...]")

    add_h2("6.3. Đề xuất các hướng tối ưu hóa mở rộng")
    add_guidance_box("6.3. Hướng nghiên cứu cải tiến", [
        "Thuật toán nhân nhanh Karatsuba: Giảm độ phức tạp phép nhân từ O(n^2) xuống O(n^(1.585)).",
        "Thuật toán nhân mô-đun Montgomery (Montgomery Multiplication): Biến đổi sang không gian Montgomery để thay thế phép chia dư bằng phép dịch bit.",
        "Chuyển đổi sang Mật mã Đường cong Elliptic (ECDH - Curve25519) để đạt mức an toàn tương đương với kích thước khóa ngắn hơn nhiều (256 bit so với 2048/3072 bit)."
    ])
    add_body("[Sinh viên trình bày các đề xuất mở rộng tại đây...]")

    # ==========================================
    # TÀI LIỆU THAM KHẢO
    # ==========================================
    add_h1("TÀI LIỆU THAM KHẢO")
    refs = [
        "1. Bộ môn Công nghệ Tri thức (2026). Đề bài Đồ án 1: Số nguyên tố & Trao đổi khóa Diffie-Hellman (Lab01.pdf). Trường ĐH Khoa học Tự nhiên, ĐHQG-HCM.",
        "2. Giáo trình Nhập môn Mã hóa Mật mã, Chương 2 (Toán học số học mô-đun & Miller-Rabin) và Chương 5 (Tính ngẫu nhiên & Khóa bí mật).",
        "3. Galbraith, S. D. (2018). Mathematics of Public Key Cryptography. Cambridge University Press. Chapter 20: The Diffie-Hellman Protocol.",
        "4. Menezes, A. J., Van Oorschot, P. C., & Vanstone, S. A. (1996). Handbook of Applied Cryptography. CRC Press. Chapter 4: Public-Key Parameters.",
        "5. NIST (2015). FIPS PUB 202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions. National Institute of Standards and Technology.",
        "6. Rescorla, E. (2018). The Transport Layer Security (TLS) Protocol Version 1.3. RFC 8446, Internet Engineering Task Force (IETF)."
    ]
    for r in refs:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.space_before = Pt(2)
        p_ref.paragraph_format.space_after = Pt(4)
        run_r = p_ref.add_run(r)
        run_r.font.name = 'Times New Roman'
        run_r.font.size = Pt(13)
        run_r.font.color.rgb = RGBColor(0, 0, 0)

    temp_src_path = os.path.join(OUTPUT_DIR, 'temp_source.docx')
    doc.save(temp_src_path)
    return temp_src_path

def build_full_report():
    print("[1/4] Tạo tài liệu nguồn nội dung sườn báo cáo...")
    src_docx = create_source_document()

    print("[2/4] Mở template và chuẩn hóa thông tin trang bìa & lời cảm ơn...")
    doc_dest = docx.Document(TEMPLATE_PATH)
    
    # Cập nhật bìa
    doc_dest.paragraphs[5].text = "BÁO CÁO ĐỒ ÁN 1: SỐ NGUYÊN TỐ & TRAO ĐỔI KHÓA DIFFIE-HELLMAN"
    doc_dest.paragraphs[6].text = "Bộ môn: Công nghệ Tri thức"
    doc_dest.paragraphs[7].text = "Giảng viên hướng dẫn: Thầy Trần Trung Điền"
    doc_dest.paragraphs[9].text = "Sinh viên thực hiện:"
    doc_dest.paragraphs[10].text = "Nguyễn Khánh Toàn - 24127252\nPhạm Nguyễn Thanh Tùng - 24127260"
    
    # Cập nhật lời cảm ơn
    doc_dest.paragraphs[12].text = "LỜI CẢM ƠN"
    doc_dest.paragraphs[13].text = (
        "Chúng em xin chân thành gửi lời biết ơn sâu sắc đến Thầy Trần Trung Điền cùng các Thầy Cô "
        "Bộ môn Công nghệ Tri thức, Khoa Công nghệ Thông tin - Trường Đại học Khoa học Tự nhiên, "
        "ĐHQG-HCM, đã tận tình truyền đạt những kiến thức nền tảng quý báu về Toán học Mật mã, "
        "Đại số trừu tượng và An toàn thông tin. Những bài giảng sâu sắc và tài liệu hướng dẫn kỹ lưỡng "
        "của Thầy đã giúp chúng em có cơ sở vững chắc để tự tay thiết kế và hiện thực thành công hệ thống "
        "số lớn cũng như giao thức trao đổi khóa Diffie-Hellman trong Đồ án 1 này."
    )

    # Danh sách mục lục mới
    toc_items = [
        ("DANH MỤC TỪ VIẾT TẮT & THUẬT NGỮ", "bm_abbrev", "3", 0),
        ("PHẦN 1: HỆ THỐNG XỬ LÝ SỐ LỚN (BIGINT 512-BIT)", "bm_p1", "4", 0),
        ("1.1. Cấu trúc dữ liệu và biểu diễn bộ nhớ", "bm_p1_1", "4", 1),
        ("1.2. Cơ chế thực thi các toán tử cơ bản", "bm_p1_2", "4", 1),
        ("1.3. Bộ phép toán đồng dư chống tràn", "bm_p1_3", "5", 1),
        ("PHẦN 2: THUẬT TOÁN KIỂM TRA SỐ NGUYÊN TỐ & SINH SAFE PRIME", "bm_p2", "6", 0),
        ("2.1. Cơ sở lý thuyết số học", "bm_p2_1", "6", 1),
        ("2.2. Thuật toán kiểm tra xác suất Miller-Rabin", "bm_p2_2", "6", 1),
        ("2.3. Sinh số nguyên tố an toàn (Safe Prime) và kỹ thuật tăng tốc", "bm_p2_3", "7", 1),
        ("PHẦN 3: TÍNH NGẪU NHIÊN TRONG MẬT MÃ HỌC & CSPRNG (ĐIỂM CỘNG)", "bm_p3", "8", 0),
        ("3.1. Phân biệt PRNG thông thường và CSPRNG", "bm_p3_1", "8", 1),
        ("3.2. Cơ chế sinh số ngẫu nhiên an toàn (FIPS 202 Keccak/SHAKE)", "bm_p3_2", "8", 1),
        ("3.3. Thuật toán sinh khóa riêng trong khoảng [2, p - 2]", "bm_p3_3", "9", 1),
        ("PHẦN 4: GIAO THỨC TRAO ĐỔI KHÓA DIFFIE-HELLMAN & ỨNG DỤNG THỰC TẾ", "bm_p4", "10", 0),
        ("4.1. Cơ chế toán học và luồng trao đổi khóa Diffie-Hellman", "bm_p4_1", "10", 1),
        ("4.2. Bài toán Logarit rời rạc (DLP) và vai trò của Safe Prime", "bm_p4_2", "10", 1),
        ("4.3. Ứng dụng thực tế: Giao thức TLS 1.3 và Perfect Forward Secrecy", "bm_p4_3", "11", 1),
        ("PHẦN 5: HƯỚNG DẪN CÀI ĐẶT & THỰC THI CHƯƠNG TRÌNH", "bm_p5", "12", 0),
        ("5.1. Cấu trúc thư mục mã nguồn và môi trường thực thi", "bm_p5_1", "12", 1),
        ("5.2. Hướng dẫn biên dịch bằng Makefile và chạy chương trình", "bm_p5_2", "12", 1),
        ("5.3. Hướng dẫn tùy biến tham số", "bm_p5_3", "13", 1),
        ("PHẦN 6: TỰ ĐÁNH GIÁ, KẾT QUẢ THỰC NGHIỆM & HƯỚNG CẢI TIẾN", "bm_p6", "14", 0),
        ("6.1. Bảng kết quả thực nghiệm và đo đạc thời gian (Benchmark)", "bm_p6_1", "14", 1),
        ("6.2. Phân tích ưu điểm và hạn chế của chương trình", "bm_p6_2", "15", 1),
        ("6.3. Đề xuất các hướng tối ưu hóa mở rộng", "bm_p6_3", "15", 1),
        ("TÀI LIỆU THAM KHẢO", "bm_refs", "16", 0)
    ]

    bookmark_keywords = {
        "DANH MỤC TỪ VIẾT TẮT": "bm_abbrev",
        "PHẦN 1: HỆ THỐNG XỬ LÝ SỐ LỚN": "bm_p1",
        "1.1. Cấu trúc dữ liệu": "bm_p1_1",
        "1.2. Cơ chế thực thi": "bm_p1_2",
        "1.3. Bộ phép toán đồng dư chống tràn": "bm_p1_3",
        "PHẦN 2: THUẬT TOÁN KIỂM TRA SỐ NGUYÊN TỐ": "bm_p2",
        "2.1. Cơ sở lý thuyết": "bm_p2_1",
        "2.2. Thuật toán kiểm tra xác suất Miller-Rabin": "bm_p2_2",
        "2.3. Sinh số nguyên tố an toàn": "bm_p2_3",
        "PHẦN 3: TÍNH NGẪU NHIÊN TRONG MẬT MÃ HỌC": "bm_p3",
        "3.1. Phân biệt PRNG": "bm_p3_1",
        "3.2. Cơ chế xây dựng bộ sinh số ngẫu nhiên": "bm_p3_2",
        "3.3. Thuật toán sinh khóa riêng": "bm_p3_3",
        "PHẦN 4: GIAO THỨC TRAO ĐỔI KHÓA": "bm_p4",
        "4.1. Cơ chế toán học": "bm_p4_1",
        "4.2. Bài toán Logarit rời rạc": "bm_p4_2",
        "4.3. Ứng dụng thực tế: Giao thức TLS": "bm_p4_3",
        "PHẦN 5: HƯỚNG DẪN CÀI ĐẶT": "bm_p5",
        "5.1. Cấu trúc thư mục": "bm_p5_1",
        "5.2. Hướng dẫn biên dịch": "bm_p5_2",
        "5.3. Hướng dẫn tùy biến": "bm_p5_3",
        "PHẦN 6: TỰ ĐÁNH GIÁ": "bm_p6",
        "6.1. Bảng kết quả thực nghiệm": "bm_p6_1",
        "6.2. Phân tích ưu điểm": "bm_p6_2",
        "6.3. Đề xuất các hướng tối ưu": "bm_p6_3",
        "TÀI LIỆU THAM KHẢO": "bm_refs"
    }

    body_dest = doc_dest._body._element

    # 1. Tìm vị trí MỤC LỤC
    idx_toc_title = None
    for i, p in enumerate(doc_dest.paragraphs):
        if 'MỤC LỤC' in p.text.upper():
            idx_toc_title = body_dest.index(p._p)
            break
    
    if idx_toc_title is None:
        raise ValueError("Không tìm thấy đề mục 'MỤC LỤC' trong template!")

    # Xóa toàn bộ nội dung cũ sau MỤC LỤC cho tới trước sectPr cuối cùng
    while body_dest[-2] != body_dest[idx_toc_title]:
        del body_dest[-2]

    print("[3/4] Chèn Mục lục mới có tab dấu chấm và PAGEREF...")
    current_insert_idx = idx_toc_title + 1
    for item in toc_items:
        p_toc = make_toc_item_element(item[0], item[1], item[2], item[3])
        body_dest.insert(current_insert_idx, p_toc)
        current_insert_idx += 1

    # Thêm trang ngắt sau mục lục để bắt đầu nội dung
    p_page_break = parse_xml(
        f'<w:p {nsdecls("w")}><w:r><w:br w:type="page"/></w:r></w:p>'
    )
    body_dest.insert(current_insert_idx, p_page_break)

    print("[4/4] Tiêm các khối nội dung sườn và chuẩn hóa style 100% 13pt đen & bảng trong suốt...")
    doc_src = docx.Document(src_docx)
    sectPr_target = body_dest[-1]
    src_body = doc_src._body._element
    src_elements = src_body[:-1]

    bm_id = 2000
    for elem in src_elements:
        elem_copy = copy.deepcopy(elem)
        elem_text = "".join([t.text for t in elem_copy.iter() if t.tag.endswith('}t')])
        for kw, bm_name in bookmark_keywords.items():
            if kw.lower() in elem_text.lower():
                add_bookmark_to_paragraph(elem_copy, bm_name, str(bm_id))
                bm_id += 1
                break
        sectPr_target.addprevious(elem_copy)

    # Chuẩn hóa toàn bộ
    enforce_document_styling(doc_dest, OUTPUT_FILE_1)
    doc_dest.save(OUTPUT_FILE_2)
    print(f"✅ Đã tạo thành công 2 file báo cáo sườn:")
    print(f"   1. {OUTPUT_FILE_1}")
    print(f"   2. {OUTPUT_FILE_2}")

    # Xóa file tạm
    if os.path.exists(src_docx):
        os.remove(src_docx)

if __name__ == '__main__':
    build_full_report()
