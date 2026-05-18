# Dò luồng thực thi chương trình
# Đoạn code hiện tại:
# weight = input("Nhập cân nặng bệnh nhân : ")
# Khi người dùng nhập:
# 65.5
# thì Python sẽ hiểu giá trị nhập vào là:
# "65.5"
# có dấu ngoặc kép, tức là chuỗi ký tự.
# Nguyên nhân gây lỗi:
# Nguyên nhân là chương trình chưa ép kiểu dữ liệu từ str sang float.
# Do đó:
# Hệ thống hiển thị số đúng
# Nhưng bản chất dữ liệu lại là chuỗi
# Không thể dùng để tính BMI hoặc phép toán y khoa

# Sửa lỗi
print("---- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ----")

name_patient = input("Nhập tên bệnh nhân : ")

weight = float(input("Nhập cân nặng bệnh nhân : "))

print("---- KIỂM TRA DỮ LIỆU LƯU TRỮ ----")
print("Bệnh nhân :", name_patient)
print("Cân nặng đã nhập :", weight)

print("CẢNH BÁO - Kiểu dữ liệu đang lưu là :", type(weight))