patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display_patients(patient_list):
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
        
    for i in range(len(patient_list)):
        bn = patient_list[i]
        print(f"{i + 1}. Mã: {bn[0]} | Tên: {bn[1]} | Giới tính: {bn[2]} | Bệnh: {bn[3]}")

def validate_gender(gender_input):
    cleaned = gender_input.strip().lower()
    if cleaned == "nam" or cleaned == "nu":
        return True
    return False

def find_patient_index(patient_list, patient_id):
    cleaned_id = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == cleaned_id:
            return i
    return -1

def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    raw_id = input("Nhập mã bệnh nhân: ")
    if raw_id.strip() == "":
        print("Mã bệnh nhân không được để trống!")
        return
    
    patient_id = raw_id.strip().upper()
    
    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    raw_name = input("Nhập tên bệnh nhân: ")
    if raw_name.strip() == "":
        print("Tên bệnh nhân không được để trống!")
        return
    patient_name = raw_name.strip().title()

    while True:
        raw_gender = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(raw_gender) == True:
            gender_cleaned = raw_gender.strip().lower()
            if gender_cleaned == "nam":
                patient_gender = "Nam"
            else:
                patient_gender = "Nu"
            break
        else:
            print("\nGiới tính không hợp lệ, vui lòng nhập lại!")

    raw_diagnosis = input("Nhập chẩn đoán bệnh: ")
    if raw_diagnosis.strip() == "":
        print("Chẩn đoán bệnh không được để trống!")
        return
    patient_diagnosis = raw_diagnosis.strip().capitalize()

    new_patient = [patient_id, patient_name, patient_gender, patient_diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    raw_id = input("Nhập mã bệnh nhân cần cập nhật: ")
    
    if raw_id.strip() == "":
        print("Mã bệnh nhân không được để trống!")
        return
        
    index = find_patient_index(patient_list, raw_id)
    
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {raw_id.strip().upper()}!")
        return
        
    patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Chẩn đoán hiện tại: {patient[3]}")
    
    raw_new_diagnosis = input("Nhập chẩn đoán mới: ")
    if raw_new_diagnosis.strip() == "":
        print("Chẩn đoán bệnh không được để trống!")
        return
        
    patient[3] = raw_new_diagnosis.strip().capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ")
    
    if keyword.strip() == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return
        
    keyword_lower = keyword.strip().lower()
    count = 0
    print("Kết quả tìm kiếm:")
    
    for i in range(len(patient_list)):
        bn = patient_list[i]
        if keyword_lower in bn[3].lower():
            count = count + 1
            print(f"{count}. Mã: {bn[0]} | Tên: {bn[1]} | Giới tính: {bn[2]} | Bệnh: {bn[3]}")
            
    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("===========================================")
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if choice == "1":
        display_patients(patients)
    elif choice == "2":
        add_patient(patients)
    elif choice == "3":
        update_diagnosis(patients)
    elif choice == "4":
        search_by_disease(patients)
    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")