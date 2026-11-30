"""Exercise 01 — String indexing and slicing."""

# TODO 1: ký tự đầu, cuối và 5 ký tự đầu.
s = "Python Journey"
print(f"Ký tự đầu: {s[0]}")
print(f"Ký tự cuối: {s[-1]}")
print(f"5 ký tự đầu: {s[:5]}")


# TODO 2: lấy 'Journey', đảo chuỗi và lấy mỗi ký tự thứ hai.
print(f"Journey: {s[7:]}")
print(f"Đảo chuỗi: {s[::-1]}")
print(f"Mỗi ký tự thứ 2: {s[::2]}")


# TODO 3: phân tích chuỗi CCCD theo lời giải chuẩn: 2 ký tự năm sinh.
# Đề có mâu thuẫn: mô tả ghi 2 số nhưng ví dụ ghi "099" (3 ký tự).
# Ưu tiên mô tả và hàm identity_parts() trong solutions/ex01_indexing_sol.py.
identity = input("Nhập CCCD (12 chữ số): ").strip()

if len(identity) != 12 or not identity.isascii() or not identity.isdigit():
    print("CCCD không hợp lệ: cần đúng 12 chữ số ASCII")
else:
    province_code = identity[:2]
    gender_code = identity[2:3]
    birth_year_code = identity[3:5]
    print(f"Tỉnh: {province_code}")
    print(f"Giới tính: {gender_code}")
    print(f"Năm sinh: {birth_year_code}")


# TODO 4: kiểm tra palindrome, bỏ khoảng trắng và không phân biệt hoa thường.
raw_text = input("Nhập chuỗi palindrome: ")
normalized = "".join(raw_text.lower().split())
is_palindrome = normalized == normalized[::-1]
print(is_palindrome)
