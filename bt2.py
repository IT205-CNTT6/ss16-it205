# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Bước 1: Tạo một bản sao độc lập, không dùng dấu bằng gán trực tiếp
    new_prescription = old_prescription.copy()
    
    # Bước 2: Thay thế tên thuốc và GÁN ĐÈ lại vào vị trí index 0
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    
    # Bước 3: Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)

# In kết quả kiểm tra
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)