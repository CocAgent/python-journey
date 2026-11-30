"""Mini-project Week 03 — Decision Ticket."""

name = input("Tên: ").strip()
age_text = input("Tuổi: ").strip()
ticket_type = input("Loại vé (standard/vip): ").strip().lower()

if not name:
    print("Tên không được rỗng")
elif not age_text.isdigit():
    print("Tuổi cần là số nguyên không âm")
else:
    age = int(age_text)

    if age > 120:
        print("Tuổi phải nằm trong khoảng 0..120")
    elif ticket_type not in ("standard", "vip"):
        print("Loại vé không hợp lệ")
    else:
        if ticket_type == "vip":
            price = 120_000
        else:
            price = 80_000

        if age < 12:
            price *= 0.5
            category = "vé trẻ em"
        elif ticket_type == "vip":
            category = "vé VIP"
        else:
            category = "vé standard"

        print(f"{name}: {category} — {round(price):,} VND")
