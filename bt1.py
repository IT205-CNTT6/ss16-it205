# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Bước 1: Xóa khoảng trắng thừa ở 2 đầu
    cleaned_diagnosis = raw_diagnosis.strip()
    
    # Bước 2: Viết hoa chữ cái đầu của mỗi từ
    proper_diagnosis = cleaned_diagnosis.title()
    
    # Bước 3: Thêm nguyên vẹn chuỗi đã chuẩn hóa vào danh sách
    current_list.append(proper_diagnosis)
    
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

# In kết quả ra màn hình Console
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)