# Week 04 — Strings, Text Processing & Regex

**Sinh viên:** Vương Nguyễn Trường Hưng  
**Repository:** `Trhung2010/python-journey`  
**Branch:** `week-04-strings`

## Giao diện thực hành

Mở [Studio Week 04](../../../../student-web/week04/index.html) bằng trình duyệt. Trang có tab cho từng exercise, practice lab và mini-project; form input, nút chạy mô phỏng, output, mã Python tham khảo và phiếu minh chứng lưu cục bộ.

Giao diện mô phỏng logic của bài Python bằng JavaScript, không thực thi trực tiếp file `.py`. Mỗi phần có liên kết đến mã Python để chạy và kiểm tra riêng tại máy.

## Phạm vi hoàn thành

| Nhóm | Nội dung |
|---|---|
| Exercise 01 | Indexing, slicing, CCCD teaching example, palindrome |
| Exercise 02 | Email normalization, string methods, name parsing, extension check, Caesar cipher |
| Exercise 03 | F-string summary, multiplication table, invoice, progress bar |
| Exercise 04 | `findall`, `search`, `fullmatch` |
| Practice Lab 01 | Keyword indexing/slicing và empty input |
| Practice Lab 02 | Normalize text, đếm từ chính xác |
| Practice Lab 03 | Regex full validation với ASCII digits |
| Mini-project | Text Analyzer |

## Quyết định và giới hạn

- CCCD: mô tả yêu cầu năm sinh gồm 2 số nhưng ví dụ ghi `099` (3 ký tự). Ưu tiên mô tả và lời giải chuẩn `identity_parts()` trong `solutions/ex01_indexing_sol.py`, vì vậy dùng slice `[3:5]`. Với chuỗi ví dụ `001099012345`, phần năm sinh theo cách này là `09`; ví dụ `099` được xem là lỗi đánh máy trong đề.
- Palindrome: chuyển chữ thường và bỏ khoảng trắng đúng theo lời giải chuẩn; dấu câu vẫn được giữ lại. Chuỗi rỗng được xem là palindrome theo phép so sánh chuỗi.
- Caesar cipher: chỉ dịch chữ cái ASCII A–Z/a–z; giữ nguyên dấu cách, số, dấu câu và ký tự tiếng Việt.
- Lab 03 dùng `[0-9]` để giới hạn chữ số ASCII đúng như đề; đây là pattern học tập giả lập.
- Text Analyzer hiển thị số lần xuất hiện của `python` theo chuỗi con (đúng hành vi `str.count()`) và theo từ riêng để phân biệt với `list.count()`.

## Chạy bài

Chạy từng file từ thư mục gốc repository, ví dụ:

```bash
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/exercises/ex01_indexing.py
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/exercises/ex02_methods.py
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/exercises/ex03_fstrings.py
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/exercises/ex04_regex_mini_lab.py
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/mini-project/text_analyzer.py
```

Practice labs có thể kiểm bằng checker chính thức với `--starter` sau khi đặt lời giải vào đúng starter path. Trong PR này, các starter gốc được giữ nguyên; phần code hoàn chỉnh nằm trong thư mục submission riêng.

## Kiểm thử

- Đã rà soát logic indexing/slicing, Caesar cipher, progress bar, regex và các input thường/biên/không hợp lệ của 3 practice labs.
- Đã đối chiếu practice labs với input/output trong `practice/README.md`.
- Chưa chạy trực tiếp `py_compile` hoặc checker chính thức trên thư mục submission; không tuyên bố các bước này đã PASS.
- Không chỉnh sửa checker, test hoặc lời giải mẫu để tạo PASS giả.

## Sử dụng AI

Bài làm có hỗ trợ AI. Người nộp cần đọc lại, tự chạy và có thể giải thích từng đoạn code, đặc biệt là slicing, string immutability, khác biệt giữa đếm chuỗi con và đếm từ, và `search` so với `fullmatch`.
