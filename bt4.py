patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

def find_patient_index(records, patient_id):
    cleaned_id = patient_id.strip().upper()
    for i in range(len(records)):
        info = records[i].split("-")
        if info[0] == cleaned_id:
            return i
    return -1

def display_records(records):
    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        print("--------------------------------------------------------------------------")
        return
        
    for i in range(len(records)):
        info = records[i].split("-")
        print(f"{i + 1}. [{info[0]}] {info[1]} | Năm sinh: {info[2]} | Chẩn đoán: {info[3]}")
    print("--------------------------------------------------------------------------")

def add_patient(records):
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    raw_id = input("Nhập mã bệnh nhân: ")
    patient_id = raw_id.strip().upper()
    
    if find_patient_index(records, patient_id) != -1:
        print("\nMã bệnh nhân đã tồn tại!")
        return
        
    raw_name = input("Nhập tên bệnh nhân: ")
    no_dash_name = raw_name.replace("-", " ")
    patient_name = no_dash_name.strip().title()
    
    while True:
        raw_year = input("Nhập năm sinh: ")
        cleaned_year = raw_year.strip()
        if cleaned_year.isdigit() == True:
            year_num = int(cleaned_year)
            if year_num >= 1900 and year_num <= 2026:
                patient_year = cleaned_year
                break
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
        
    raw_diagnosis = input("Nhập chẩn đoán: ")
    no_dash_diagnosis = raw_diagnosis.replace("-", " ")
    patient_diagnosis = no_dash_diagnosis.strip().capitalize()
    
    new_record = patient_id + "-" + patient_name + "-" + patient_year + "-" + patient_diagnosis
    records.append(new_record)
    print("\nThêm hồ sơ bệnh nhân thành công!")

def update_diagnosis(records):
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    index = find_patient_index(records, raw_id)
    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {raw_id.strip().upper()}!")
        return
        
    info = records[index].split("-")
    print(f"\nTìm thấy bệnh nhân: {info[1]}")
    print(f"Chẩn đoán hiện tại: {info[3]}")
    
    raw_new_diagnosis = input("Nhập chẩn đoán mới: ")
    no_dash_new = raw_new_diagnosis.replace("-", " ")
    new_diagnosis = no_dash_new.strip().capitalize()
    
    new_record = info[0] + "-" + info[1] + "-" + info[2] + "-" + new_diagnosis
    records[index] = new_record
    print("\nCập nhật chẩn đoán thành công!")

def generate_age_report(records):
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0
    
    current_year = 2026
    
    for i in range(len(records)):
        info = records[i].split("-")
        birth_year = int(info[2])
        age = current_year - birth_year
        
        if age < 16:
            tre_em = tre_em + 1
        elif age >= 16 and age <= 60:
            truong_thanh = truong_thanh + 1
        else:
            cao_tuoi = cao_tuoi + 1
            
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")
    print("==================================================")
    
    choice = input("Chọn chức năng (1-5): ")
    
    if choice == "1":
        display_records(patient_records)
    elif choice == "2":
        add_patient(patient_records)
    elif choice == "3":
        update_diagnosis(patient_records)
    elif choice == "4":
        generate_age_report(patient_records)
    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")