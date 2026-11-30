# Mini-project — Text Analyzer

## Chức năng
- Từ chối input rỗng hoặc chỉ có khoảng trắng.
- Chuẩn hóa bằng `strip()`, `lower()`, `split()`, `join()`.
- Thống kê số ký tự và số từ sau chuẩn hóa.
- Đếm keyword `python` theo từ chính xác và theo chuỗi con để minh họa sự khác biệt.
- Trích mã khóa học dạng `PJ-` + 3 chữ số ASCII bằng Regex.
- Hiển thị output theo từng dòng dễ kiểm tra.

## Chạy
Từ thư mục gốc repository:

```bash
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/mini-project/text_analyzer.py
```

## Ví dụ
Input:
`  Python is pythonic. PJ-101 and PJ-205  `

Output bao gồm:
- normalized text đã bỏ khoảng trắng thừa và chuyển chữ thường;
- characters và words;
- exact word count của `python`;
- substring count của `python` (có thể tính cả phần nằm trong `pythonic`);
- danh sách course codes `PJ-101`, `PJ-205`.
