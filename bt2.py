# Chương trình cũ không bị lỗi cú pháp nên vẫn chạy bình thường.
# Tuy nhiên hàm input() trong Python luôn trả về kiểu string (str).
# Vì vậy dù nhập số cân nặng, dữ liệu vẫn bị lưu dưới dạng chuỗi.
# Điều này có thể gây sai khi tính toán dữ liệu y tế.

print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")

name_patient = input("Nhập tên bệnh nhân: ")

# Ép kiểu sang float
weight = float(input("Nhập cân nặng bệnh nhân: "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân:", name_patient)
print("Cân nặng đã nhập:", weight)

# Kiểm tra kiểu dữ liệu
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là:", type(weight))

# Sau khi sửa:
# type(weight) => <class 'float'>