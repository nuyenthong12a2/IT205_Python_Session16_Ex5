# PHẦN 1: PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP (DOCUMENTATION)Để đảm bảo nguyên tắc chống dồn cục bộ và tái sử dụng mã nguồn, hệ thống sẽ được xây dựng dựa trên 2 hàm phụ trợ cốt lõi để bóc tách dữ liệu chuỗi phức tạp.1. Phân tích 2 hàm phụ trợ (Helper Functions)A. Hàm phụ trợ 1: find_patient_index(patients, er_id)Mục đích: Tìm vị trí index của một bệnh nhân trong danh sách thông qua Mã ER.Input: * patients: list chứa các chuỗi thông tin bệnh nhân (Mã ER|Tên|HR|TEMP).er_id: str mã bệnh nhân cần tìm (đã chuẩn hóa viết hoa, xóa khoảng trắng).Output: int vị trí index từ 0 đến len-1 nếu tìm thấy; trả về -1 nếu không tồn tại.Thuật toán xử lý chuỗi:Duyệt qua danh sách patients bằng vòng lặp for i in range(len(patients)).Sử dụng phương thức .split("|") để bóc tách chuỗi tại vị trí i. Thành phần đầu tiên parts[0] chính là Mã ER.So sánh parts[0] == er_id. Nếu khớp, trả về ngay chỉ số i.Nếu kết thúc vòng lặp không khớp ca nào, trả về -1.B. Hàm phụ trợ 2: extract_vital_value(vital_string)Mục đích: Bóc tách lấy giá trị số từ cụm dữ liệu sinh hiệu dạng chuỗi dính liền chữ (ví dụ: biến "HR:115" thành số thực 115.0).Input: vital_string: str chuỗi sinh hiệu cần tách (ví dụ: "HR:115" hoặc "TEMP:39.5").Output: float giá trị số sau khi tách.Lựa chọn thuật toán: Sử dụng giải pháp .split(":") thay vì Slicing (Cắt chuỗi cố định).Lý do lựa chọn: Độ dài tiền tố có thể thay đổi (HR có 2 ký tự, TEMP có 4 ký tự). Việc chia chuỗi dựa trên ký tự phân tách : giúp giải pháp linh hoạt, ngắn gọn và không lo sai lệch vị trí chỉ mục tĩnh.Các bước xử lý:Gọi parts = vital_string.split(":"). Chuỗi sẽ được cắt thành mảng gồm 2 phần tử (Ví dụ: ["HR", "115"]).Lấy phần tử thứ hai parts[1] (chứa chuỗi số "115").Ép kiểu dữ liệu chuỗi số này sang số thực bằng hàm float(parts[1]) và trả về kết quả.2. Thiết kế các hàm nghiệp vụ chínhdisplay_dashboard(patients): Kiểm tra nếu danh sách rỗng thì in thông báo. Ngược lại, duyệt danh sách, dùng .split("|") rã chuỗi để lấy 4 thông tin. Tiếp tục dùng extract_vital_value() hoặc .split(":") loại bỏ chữ HR: và TEMP: để in ra giao diện căn lề thẳng hàng ({ten_bn:<20}).admit_patient(patients): Thực hiện kiểm tra tuần tự đầu vào: check rỗng mã/tên, gọi find_patient_index check trùng (Bẫy 1). Bắt nhập nhịp tim (> 0) và nhiệt độ ($\ge 36.5$), xử lý chuỗi nhập vào bằng cách thay thế dấu chấm để check .isdigit() (Bẫy 2). Khóa thông tin bằng f-string phối hợp dấu | rồi .append().update_vitals(patients): Nhập mã ER $\rightarrow$ Tìm index bằng hàm helper. Nếu có, bóc tách chuỗi cũ thành mảng qua .split("|"). Cho y tá chọn loại sinh hiệu (1 hoặc 2), nhập giá trị mới, validate dữ liệu số rồi cập nhật đè vào vị trí parts[2] hoặc parts[3]. Dùng "|".join(parts) đóng gói lại chuỗi và ghi đè vào danh sách gốc.trigger_red_alert(patients): Khởi tạo danh sách kết quả nguy kịch. Duyệt qua từng bệnh nhân, dùng extract_vital_value() chuyển đổi giá trị HR và TEMP sang dạng số thực. Kiểm tra điều kiện: $HR > 100$ hoặc $TEMP \ge 39.0$. Nếu thỏa mãn, định dạng chuỗi hiển thị đưa vào danh sách cảnh báo.discharge_patient(patients): Nhập mã ER $\rightarrow$ Tìm kiếm index. Nếu tìm thấy, thực hiện tách chuỗi lấy tên bệnh nhân để in thông báo cá nhân hóa, sau đó gọi phương thức .pop(index) để giải phóng hồ sơ khỏi danh sách. 

def find_patient_index(patients, er_id):
    """Hàm phụ trợ: Tìm chỉ số index của bệnh nhân qua Mã ER"""
    for i in range(len(patients)):
        current_id = patients[i].split("|")[0]
        if current_id == er_id:
            return i
    return -1


def extract_vital_value(vital_string):
    """Hàm phụ trợ: Tách lấy giá trị số thực từ chuỗi sinh hiệu (ví dụ 'HR:115' -> 115.0)"""
    try:
        parts = vital_string.split(":")
        return float(parts[1])
    except (IndexError, ValueError):
        return 0.0


def is_valid_float(val_str):
    """Hàm hỗ trợ kiểm tra xem một chuỗi có phải là số thực dương hay không"""
   
    clean_str = val_str.replace(".", "", 1)
    return clean_str.isdigit() and float(val_str) > 0


def display_dashboard(patients):
    """Chức năng 1: Bảng theo dõi bệnh nhân"""
    if not patients:
        print("\nKhoa cấp cứu hiện đang trống.")
        return
    
    print("\n--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")
    for idx, patient in enumerate(patients, 1):
        parts = patient.split("|")
        ma_er = parts[0]
        ten_bn = parts[1]
        
        
        hr_val = int(extract_vital_value(parts[2]))
        temp_val = extract_vital_value(parts[3])
        
        print(f"{idx}. [{ma_er}] {ten_bn:<18} | Nhịp tim: {hr_val} bpm  | Nhiệt độ: {temp_val:.1f} °C")
    print("-----------------------------------------------------------------")


def admit_patient(patients):
    """Chức năng 2: Tiếp nhận ca cấp cứu mới"""
    print("\n--- TIẾP NHẬN CA CẤP CỨU MỚI ---")
    
   
    ma_er = input("Nhập mã ER: ").strip().upper()
    if not ma_er:
        print("Mã ER không được để trống!")
        return
        
  
    if find_patient_index(patients, ma_er) != -1:
        print("\nMã ca cấp cứu đã tồn tại!")
        return


    ten_bn_raw = input("Nhập tên bệnh nhân: ").strip()
    if not ten_bn_raw:
        print("Tên bệnh nhân không được để trống!")
        return
    
    ten_bn = " ".join(ten_bn_raw.split()).title()

   
    while True:
        hr_raw = input("Nhập nhịp tim HR: ").strip()
        if hr_raw.isdigit() and int(hr_raw) > 0:
            hr_str = f"HR:{int(hr_raw)}"
            break
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")

  
    while True:
        temp_raw = input("Nhập nhiệt độ TEMP: ").strip()
        if is_valid_float(temp_raw):
            temp_val = float(temp_raw)
            if temp_val >= 36.5:
                temp_str = f"TEMP:{temp_val:.1f}"
                break
        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")

   
    new_patient = f"{ma_er}|{ten_bn}|{hr_str}|{temp_str}"
    patients.append(new_patient)
    
    print("\nTiếp nhận ca cấp cứu mới thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(new_patient)


def update_vitals(patients):
    """Chức năng 3: Cập nhật lại sinh hiệu bệnh nhân"""
    print("\n--- CẬP NHẬT LẠI SINH HIỆU ---")
    ma_er = input("Nhập mã ER cần cập nhật: ").strip().upper()
    
    idx = find_patient_index(patients, ma_er)
    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
        
    parts = patients[idx].split("|")
    ten_bn = parts[1]
    hr_current = int(extract_vital_value(parts[2]))
    temp_current = extract_vital_value(parts[3])
    
    print(f"Tìm thấy bệnh nhân: {ten_bn}")
    print(f"Sinh hiệu hiện tại: HR:{hr_current} | TEMP:{temp_current:.1f}")
    print("Bạn muốn cập nhật:\n1. Nhịp tim HR\n2. Nhiệt độ TEMP")
    
    choice = input("Chọn loại sinh hiệu: ").strip()
    
    if choice == "1":
        while True:
            new_hr = input("Nhập nhịp tim mới: ").strip()
            if new_hr.isdigit() and int(new_hr) > 0:
                parts[2] = f"HR:{int(new_hr)}"
                break
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
        print("\nCập nhật nhịp tim thành công!")
        
    elif choice == "2":
        while True:
            new_temp = input("Nhập nhiệt độ mới: ").strip()
            if is_valid_float(new_temp):
                new_temp_val = float(new_temp)
                if new_temp_val >= 36.5:
                    parts[3] = f"TEMP:{new_temp_val:.1f}"
                    break
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
        print("\nCập nhật nhiệt độ thành công!")
        
    else:
        print("\nLựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")
        return

    # Tiến hành đóng gói ghép chuỗi lại và ghi đè vị trí cũ
    patients[idx] = "|".join(parts)


def trigger_red_alert(patients):
    """Chức năng 4: BÁO ĐỘNG ĐỎ - Lọc danh sách ca bệnh nguy kịch"""
    if not patients:
        print("\nKhoa cấp cứu hiện đang trống.")
        return
        
    critical_patients = []
    
    for patient in patients:
        parts = patient.split("|")
        ma_er = parts[0]
        ten_bn = parts[1]
        hr_val = extract_vital_value(parts[2])
        temp_val = extract_vital_value(parts[3])
        
    
        if hr_val > 100 or temp_val >= 39.0:
            critical_patients.append({
                "id": ma_er,
                "name": ten_bn,
                "hr": int(hr_val),
                "temp": temp_val
            })
            
    if not critical_patients:
        print("\n--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return

    print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
    for i, p in enumerate(critical_patients, 1):
        print(f"{i}. [{p['id']}] {p['name']:<18} | HR: {p['hr']} bpm | TEMP: {p['temp']:.1f} °C | CẦN XỬ LÝ KHẨN CẤP")
    print("-----------------------------------------------------")
    print(f"Tổng số ca nguy kịch: {len(critical_patients)}")


def discharge_patient(patients):
    """Chức năng 5: Xuất viện / Chuyển khoa (Xóa hồ sơ khỏi bảng theo dõi)"""
    print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")
    ma_er = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()
    
    if not ma_er:
        print("Mã ER không được để trống!")
        return
        
  
    idx = find_patient_index(patients, ma_er)
    if idx == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return
        
  
    patient_name = patients[idx].split("|")[1]
    patients.pop(idx)
    
    print(f"Đã chuyển khoa thành công cho bệnh nhân {patient_name}!")


def main():
    """Hàm main giữ luồng điều khiển terminal menu"""
   
    er_patients = [
        "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
        "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
        "ER03|Le Van Cuong|HR:130|TEMP:38.2"
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
        print("1. Bảng theo dõi bệnh nhân")
        print("2. Tiếp nhận ca cấp cứu mới")
        print("3. Cập nhật lại sinh hiệu")
        print("4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch")
        print("5. Xuất viện / Chuyển khoa")
        print("6. Thoát chương trình")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_dashboard(er_patients)
        elif choice == "2":
            admit_patient(er_patients)
        elif choice == "3":
            update_vitals(er_patients)
        elif choice == "4":
            trigger_red_alert(er_patients)
        elif choice == "5":
            discharge_patient(er_patients)
        elif choice == "6":
            print("\nKết thúc ca trực. Cảm ơn bác sĩ và các y tá!")
            break
        else:
            print("\nLựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 6.")


if __name__ == "__main__":
    main()