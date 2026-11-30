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


# TODO 3: phân tích chuỗi CCCD theo ví dụ của đề.
# Lưu ý: ví dụ cho năm sinh '099' (3 ký tự), dù mô tả ghi 2 số.
identity = input("Nhập CCCD (12 chữ số): ").strip()

if len(identity) != 12 or not identity.isascii() or not identity.isdigit():
    print("CCCD không hợp lệ: cần đúng 12 chữ số ASCII")
else:
    province_code = identity[:2]
    gender_code = identity[2]
    birth_year_code = identity[3:6]
    print(f"Tỉnh: {province_code}")
    print(f"Giới tính: {gender_code}")
    print(f"Năm sinh: {birth_year_code}")


# TODO 4: kiểm tra palindrome, không phân biệt hoa thường và bỏ ký tự phân cách.
raw_text = input("Nhập chuỗi palindrome: ")
normalized = "".join(char.lower() for char in raw_text if char.isalnum())
is_palindrome = normalized == normalized[::-1] if normalized else False
print(is_palindrome)
