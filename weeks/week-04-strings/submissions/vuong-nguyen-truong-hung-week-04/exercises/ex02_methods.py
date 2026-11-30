"""Exercise 02 — String methods and Caesar cipher."""

# TODO 1: normalize email.
email = "  User@Example.COM  "
normalized_email = email.strip().lower()
print(normalized_email)


# TODO 2: title case, count 'o', replace 'python'.
sentence = "hello world python programming"
print(sentence.title())
print(sentence.count("o"))
print(sentence.replace("python", "PYTHON"))


# TODO 3: split full name into first and last name.
full_name = input("Nhập họ tên đầy đủ: ").strip()
name_parts = full_name.split()

if len(name_parts) < 2:
    print("Vui lòng nhập ít nhất họ và tên")
else:
    print(f"Họ: {name_parts[0]}")
    print(f"Tên: {name_parts[-1]}")


# TODO 4: check supported filename extensions.
filename = input("Tên file: ").strip()
is_supported = filename.lower().endswith((".py", ".txt", ".csv"))
print("File hợp lệ" if is_supported else "File không hợp lệ")


# TODO 5: Caesar cipher, preserving case and non-ASCII/non-letter characters.
message = input("Chuỗi cần mã hóa: ")
shift_text = input("Số bước dịch: ").strip()

try:
    shift = int(shift_text) % 26
except ValueError:
    print("Shift phải là số nguyên")
else:
    encrypted_chars = []
    for char in message:
        if "a" <= char <= "z":
            encrypted_chars.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= char <= "Z":
            encrypted_chars.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        else:
            encrypted_chars.append(char)

    print("Kết quả:", "".join(encrypted_chars))
