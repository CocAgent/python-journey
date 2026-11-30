"""Exercise 03 — F-string formatting."""

# TODO 1: student summary.
ten = "An"
tuoi = 20
diem = 8.567
print(f"Học sinh {ten}, {tuoi} tuổi, điểm TB: {diem:.2f}")


# TODO 2: multiplication table of 5 with aligned columns.
for multiplier in range(1, 11):
    print(f"5 x {multiplier:>2} = {5 * multiplier:>3}")


# TODO 3: formatted invoice (20-character product column, 10-character price column).
items = [
    ("Cà phê", 35_000),
    ("Bánh mì", 25_000),
    ("Nước suối", 10_000),
]
total = sum(price for _, price in items)

print("=" * 30)
print(f"{'SẢN PHẨM':<20}{'GIÁ (VNĐ)':>10}")
print("-" * 30)
for name, price in items:
    print(f"{name:<20}{price:>10,}")
print("-" * 30)
print(f"{'TỔNG CỘNG':<20}{total:>10,}")
print("=" * 30)


# TODO 4: progress bar with input validation.
percent_text = input("Tiến độ (0-100): ").strip()

try:
    percent = int(percent_text)
except ValueError:
    print("Phần trăm phải là số nguyên")
else:
    if not 0 <= percent <= 100:
        print("Phần trăm phải nằm trong khoảng 0..100")
    else:
        filled = percent // 5
        bar = "█" * filled + "░" * (20 - filled)
        print(f"[{bar}] {percent}%")
