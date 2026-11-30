# Week 04 — Strings, Text Processing & Regex

**Sinh viên:** Vương Nguyễn Trường Hưng  
**Repository:** `Trhung2010/python-journey`  
**Branch:** `week-04-strings`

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

- CCCD: đề bài ghi năm sinh là 2 số tiếp theo nhưng ví dụ lại ghi `099` (3 số). Bài này ưu tiên **ví dụ đầu ra cụ thể** `001099012345 → 00 / 1 / 099`, nên lấy lát cắt `[3:6]`. Đây là cách diễn giải cho bài tập, không phải hướng dẫn phân tích CCCD chính thức.
- Palindrome: chuẩn hóa chữ thường và bỏ khoảng trắng/ký tự không phải chữ-số trước khi so sánh.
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

## Kiểm thử đã thực hiện

- Đã rà soát logic các bài indexing/slicing, Caesar cipher, progress bar, regex và các input thường/biên/không hợp lệ của 3 practice labs.
- Đã đối chiếu các practice labs với input/output trong `practice/README.md`.
- Chưa chạy trực tiếp `py_compile` hoặc checker chính thức trên thư mục submission; không tuyên bố các bước này đã PASS.
- Không chỉnh sửa checker, test hoặc lời giải mẫu để tạo PASS giả.

## Sử dụng AI

Bài làm có hỗ trợ AI. Người nộp cần đọc lại, tự chạy và có thể giải thích từng đoạn code, đặc biệt là slicing, string immutability, khác biệt giữa đếm chuỗi con và đếm từ, và `search` so với `fullmatch`.
