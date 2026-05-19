CURRENT_YEAR = 2026
name = input("Nhập tên bệnh nhân: ")
birth_date = int(input("Nhập năm sinh: "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
medical_cost = float(input("Nhập chi phí khám bệnh: "))
if name.strip() == "":
    print("Lỗi: Tên bệnh nhân không được để trống.")
    exit()

if birth_date < 1900 or birth_date > CURRENT_YEAR:
    print("Lỗi: Năm sinh không hợp lệ.")
    exit()

if sick_days < 0:
    print("Lỗi: Số ngày bị bệnh phải lớn hơn 0.")
    exit()

if temperature < 30 or temperature > 45:
    print("Lỗi: Nhiệt độ cơ thể không hợp lệ.")
    exit()

if medical_cost < 0:
    print("Lỗi: Chi phí khám bệnh không được âm.")
    exit()

age = CURRENT_YEAR - birth_date
additional_cost = medical_cost * 0.1
total_cost = medical_cost + additional_cost

if temperature > 38 and sick_days > 3:
    status = "Nguy hiểm"
elif temperature > 38:
    status = "Sốt cao"
elif temperature > 37.5:
    status = "Sốt nhẹ"
else:
    status = "Bình thường"

if status == "Nguy hiểm":
    if age > 60:
        priority = "Cấp cứu" 
    else:
        priority = "Ưu tiên cao"
else:
    priority = "Bình thường"

if total_cost > 500000:
    cost_status = "cao"
else:
    cost_status = "Thấp"

print("\n--- KẾT QUẢ ---")
print(f"Tên: {name}")
print(f"Tuổi: {age}")
print(f"Nhiệt độ: {temperature}°C")
print(f"Số ngày bệnh: {sick_days}\n")
print(f"Tình trạng: {status}")
print(f"Mức độ ưu tiên: {priority}\n")
print(f"Tổng chi phí: {total_cost:} VND")
print(f"Mức chi phí: {cost_status}")