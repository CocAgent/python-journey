"""Bài tập 02 — toán tử logic and/or/not."""

# TODO 1: Kiểm tra điều kiện lái xe.
age = int(input("Tuổi: "))
has_license = input("Có bằng lái? (y/n): ").strip().lower() == "y"
is_sober = input("Tỉnh táo? (y/n): ").strip().lower() == "y"

if age >= 18 and has_license and is_sober:
    print("Đủ điều kiện lái xe")
else:
    print("Không đủ điều kiện lái xe")


# TODO 2: Kiểm tra và phân loại tam giác.
side_a = float(input("Cạnh a: "))
side_b = float(input("Cạnh b: "))
side_c = float(input("Cạnh c: "))

if side_a <= 0 or side_b <= 0 or side_c <= 0:
    print("Tam giác không hợp lệ")
elif (
    side_a + side_b <= side_c
    or side_a + side_c <= side_b
    or side_b + side_c <= side_a
):
    print("Tam giác không hợp lệ")
elif side_a == side_b == side_c:
    print("Tam giác đều")
elif side_a == side_b or side_a == side_c or side_b == side_c:
    print("Tam giác cân")
else:
    print("Tam giác thường")


# TODO 3: Kiểm tra mật khẩu mạnh.
password = input("Mật khẩu: ")

has_uppercase = any(char.isupper() for char in password)
has_lowercase = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)

if (
    len(password) >= 8
    and has_uppercase
    and has_lowercase
    and has_digit
):
    print("Mật khẩu mạnh")
else:
    print("Mật khẩu chưa đủ mạnh")


# TODO 4: FizzBuzz.
number = int(input("Nhập số nguyên: "))

if number % 3 == 0 and number % 5 == 0:
    print("FizzBuzz")
elif number % 3 == 0:
    print("Fizz")
elif number % 5 == 0:
    print("Buzz")
else:
    print(number)
