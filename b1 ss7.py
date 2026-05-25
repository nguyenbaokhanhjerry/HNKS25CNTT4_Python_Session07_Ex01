student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name.strip()
student_name.title()

student_code.strip()
student_code.upper()

email.strip()
email.lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

# 1: Phân tích lỗi
# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# -> Vì strip() không thay đổi trực tiếp chuỗi gốc mà trả về một chuỗi mới
# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
# -> Vì kết quả của title() chưa được gán lại cho biến student_name
# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# -> Vì kết quả của upper() chưa được gán lại cho biến student_code
# Vì sao email.lower() không làm email chuyển thành chữ thường?
# -> Vì kết quả của lower() chưa được gán lại cho biến email
# Muốn các phương thức xử lý chuỗi có hiệu lực, cần làm gì?
# -> Cần gán kết quả trả về lại cho biến

# 2: Sửa lỗi
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip()
student_name = student_name.title()

student_code = student_code.strip()
student_code = student_code.upper()

email = email.strip()
email = email.lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)