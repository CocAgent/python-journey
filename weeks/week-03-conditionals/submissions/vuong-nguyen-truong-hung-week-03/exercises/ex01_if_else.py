"""Bài tập 01 — if/elif/else cơ bản."""

# TODO 1: Phân loại nhóm tuổi.
age = int(input("Tuổi: "))

if age < 0:
    print("Tuổi không hợp lệ")
elif age < 13:
    print("Thiếu nhi")
elif age <= 17:
    print("Thiếu niên")
elif age <= 64:
    print("Người lớn")
else:
    print("Người cao tuổi")


# TODO 2: Xếp loại điểm trong khoảng 0..10.
score = float(input("Điểm (0-10): "))

if score < 0 or score > 10:
    print("Điểm không hợp lệ")
elif score >= 9:
    print("Xuất sắc")
elif score >= 8:
    print("Giỏi")
elif score >= 6.5:
    print("Khá")
elif score >= 5:
    print("TB")
else:
    print("Yếu")


# TODO 3: Kiểm tra năm nhuận theo quy tắc Gregorian.
year = int(input("Năm: "))

if year <= 0:
    print("Năm không hợp lệ")
elif (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Năm nhuận")
else:
    print("Không phải năm nhuận")


# TODO 4: Tìm số lớn nhất trong ba số, không dùng max().
number_a = float(input("Số thứ nhất: "))
number_b = float(input("Số thứ hai: "))
number_c = float(input("Số thứ ba: "))

largest = number_a
if number_b > largest:
    largest = number_b
if number_c > largest:
    largest = number_c

print(f"Số lớn nhất: {largest:g}")
