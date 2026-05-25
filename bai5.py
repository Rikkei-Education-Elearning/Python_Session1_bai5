# Bài tập: Kiosk Khai Báo Tự Phục Vụ Cho Bệnh Viện

# Phân tích bài toán
#
# Chương trình mô phỏng một kiosk tự phục vụ đặt tại bệnh viện.
# Bệnh nhân sẽ tự nhập thông tin cá nhân và các chỉ số sinh hiệu.
#
# Các thông tin cần thu thập:
# - Họ và tên bệnh nhân
# - Mã bệnh nhân
# - Tuổi
# - Nhiệt độ cơ thể
# - Nhịp tim
# - Cân nặng
#
# Kiểu dữ liệu mong muốn:
#
# patient_name       -> str
# patient_code       -> str
# age                -> int
# body_temperature   -> float
# heart_rate         -> int
# weight             -> float
#
# Luồng hoạt động của chương trình:
#
# 1. Hiển thị lời chào.
# 2. Cho người dùng nhập thông tin.
# 3. Ép kiểu dữ liệu về đúng định dạng.
# 4. In phiếu khám bệnh điện tử.
# 5. In log hệ thống để kiểm tra kiểu dữ liệu.
#
# Có thể ép kiểu theo 2 cách:
#
# Cách 1:
# age = int(input(...))
# body_temperature = float(input(...))
#
# Ưu điểm:
# - Code ngắn hơn.
# - Ít biến hơn.
#
# Nhược điểm:
# - Khó kiểm tra dữ liệu gốc khi có lỗi.
#
# Cách 2:
# age_input = input(...)
# body_temperature_input = input(...)
#
# age = int(age_input)
# body_temperature = float(body_temperature_input)
#
# Ưu điểm:
# - Dễ kiểm tra dữ liệu nhập vào.
# - Dễ sửa lỗi hơn.
#
# Nhược điểm:
# - Cần nhiều biến hơn.
#
# Trong bài này chọn cách 2 vì dễ theo dõi dữ liệu
# và phù hợp với yêu cầu kiểm tra thông tin bệnh nhân.


# Khối khởi tạo

print("====================================")
print(" KIOSK KHAI BÁO THÔNG TIN BỆNH NHÂN ")
print("====================================")

# Khối thu thập dữ liệu
patient_name = input( "Nhập họ tên bệnh nhân (Ví dụ: Nguyễn Văn A): ")
patient_code = input("Nhập mã bệnh nhân (Ví dụ: BN001): ")
age_input = input("Nhập tuổi (Ví dụ: 20): ")
body_temperature_input = input("Nhập nhiệt độ cơ thể theo độ C (Ví dụ: 37.5): ")
heart_rate_input = input("Nhập nhịp tim theo nhịp/phút (Ví dụ: 80): ")
weight_input = input("Nhập cân nặng theo kg (Ví dụ: 55.5): ")

# Khối xử lý ép kiểu
age = int(age_input)
body_temperature = float(body_temperature_input)
heart_rate = int(heart_rate_input)
weight = float(weight_input)
# Khối hiển thị phiếu khám

print("\n")
print("========== PHIẾU KHÁM BỆNH ==========")
print("Họ tên bệnh nhân:", patient_name)
print("Mã bệnh nhân:", patient_code)
print("Tuổi:", age)
print("Nhiệt độ cơ thể:", body_temperature, "độ C")
print("Nhịp tim:", heart_rate, "nhịp/phút")
print("Cân nặng:", weight, "kg")
print("\nTrạng thái: Tiếp nhận thành công.")

# Khối hiển thị log hệ thống
print("\n")
print("========== LOG HỆ THỐNG ==========")
print("patient_name      ->", type(patient_name))
print("patient_code      ->", type(patient_code))
print("age               ->", type(age))
print("body_temperature  ->", type(body_temperature))
print("heart_rate        ->", type(heart_rate))
print("weight            ->", type(weight))