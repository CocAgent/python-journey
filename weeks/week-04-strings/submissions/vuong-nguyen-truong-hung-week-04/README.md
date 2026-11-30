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
- Text Analyzer hiển thị cả số lần xuất hiện dưới dạng chuỗi con và số lần xuất hiện như một từ riêng để làm rõ khác biệt giữa `str.count()` và `list.count()`.

## Chạy bài

Chạy từng file từ thư mục gốc repository, ví dụ:

```bash
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/exercises/ex01_indexing.py
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/exercises/ex02_methods.py
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/exercises/ex03_fstrings.py
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/exercises/ex04_regex_mini_lab.py
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/mini-project/text_analyzer.py
```

Practice labs có thể kiểm bằng checker chính thức với `--starter` sau khi chép/đặt lời giải vào đúng starter path. Trong PR này, các starter gốc được giữ nguyên; phần code hoàn chỉnh nằm trong thư mục submission riêng.

## Kiểm thử đã thực hiện

- Kiểm tra cú pháp bằng `py_compile` cho toàn bộ file Python trong submission.
- Kiểm tra các hàm Caesar, palindrome, chuẩn hóa text, trích mã và kiểm mã bằng các trường hợp thường/biên.
- Practice labs được đối chiếu với input/output trong `practice/README.md`.
- Không chỉnh sửa checker, test hoặc lời giải mẫu để tạo PASS giả.

## Sử dụng AI

Bài làm có hỗ trợ AI. Người nộp cần đọc lại, tự chạy và có thể giải thích từng đoạn code, đặc biệt là slicing, string immutability, khác biệt giữa đếm chuỗi con và đếm từ, và `search` so với `fullmatch`.
