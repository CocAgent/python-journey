# Mini-project — Text Analyzer

## Chức năng
- Từ chối input rỗng hoặc chỉ có khoảng trắng.
- Chuẩn hóa bằng \`strip()\`, \`lower()\`, \`split()\`, \`join()\`.
- Thống kê số ký tự và số từ sau chuẩn hóa.
- Đếm \`python\` theo chuỗi con bằng \`str.count()\`, đồng thời đếm từ riêng bằng \`list.count()\` để thấy sự khác biệt (ví dụ \`pythonic\`).
- Trích mã khóa học dạng \`PJ-\` + 3 chữ số bằng Regex \`PJ-\d{3}\`, theo đúng starter chính thức.
- Hiển thị output theo từng dòng dễ kiểm tra.

## Chạy
Từ thư mục gốc repository:

\`\`\`bash
python weeks/week-04-strings/submissions/vuong-nguyen-truong-hung-week-04/mini-project/text_analyzer.py
\`\`\`

## Ví dụ
Input:
\`  Python is pythonic. PJ-101 and PJ-205  \`

Output bao gồm:
- normalized text đã bỏ khoảng trắng thừa và chuyển chữ thường;
- characters và words;
- \`python_count\` đếm chuỗi con, bao gồm phần \`python\` trong \`pythonic\`;
- \`python_exact_word_count\` chỉ đếm từ riêng \`python\`;
- danh sách course codes \`PJ-101\`, \`PJ-205\`.
