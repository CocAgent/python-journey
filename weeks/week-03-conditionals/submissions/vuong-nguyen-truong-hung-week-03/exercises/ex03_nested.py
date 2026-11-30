"""Bài tập 03 — điều kiện lồng nhau và guard validation."""

# TODO 1: ATM — kiểm tra số dư, số tiền rút và mệnh giá.
balance = int(input("Số dư hiện tại (VND): "))
withdrawal = int(input("Số tiền muốn rút (VND): "))

if withdrawal <= 0:
    print("Số tiền rút phải lớn hơn 0")
elif withdrawal > balance:
    print("Số dư không đủ")
elif withdrawal % 50_000 != 0:
    print("Số tiền phải là bội số của 50.000 VND")
else:
    remaining_balance = balance - withdrawal
    print(f"Rút tiền thành công. Số dư còn lại: {remaining_balance:,} VND")


# TODO 2: Phân loại BMI.
height = float(input("Chiều cao (m): "))
weight = float(input("Cân nặng (kg): "))

if height <= 0 or weight <= 0:
    print("Chiều cao và cân nặng phải lớn hơn 0")
else:
    bmi = weight / (height ** 2)
    print(f"BMI: {bmi:.1f}")

    if bmi < 18.5:
        print("Thiếu cân — nên xây dựng chế độ dinh dưỡng phù hợp")
    elif bmi < 25:
        print("Bình thường — tiếp tục duy trì")
    elif bmi < 30:
        print("Thừa cân — nên chú ý vận động và dinh dưỡng")
    else:
        print("Béo phì — nên tham khảo ý kiến bác sĩ")


# TODO 3: Tính giá vé xem phim.
ticket_type = input("Loại vé (thuong/vip): ").strip().lower()
day_type = input("Ngày (thuong/cuoi_tuan): ").strip().lower()
age = int(input("Tuổi: "))

if ticket_type not in ("thuong", "vip") or day_type not in (
    "thuong",
    "cuoi_tuan",
):
    print("Loại vé hoặc ngày không hợp lệ")
elif age < 0:
    print("Tuổi không hợp lệ")
else:
    if ticket_type == "vip":
        price = 120_000
    else:
        price = 80_000

    if day_type == "cuoi_tuan":
        price *= 1.3

    if age < 12 or age >= 65:
        price *= 0.5
    elif 18 <= age <= 25:
        price *= 0.8

    print(f"Giá vé: {round(price):,} VND")
