'''
Khởi tạo biến: is_system_running = True

Trong khi is_system_running == True:
    In tieu de Kiosk HR
    
    1. Nhập employee_id (Vòng lặp validation dùng biến cờ hiệu is_id_valid)
    2. Nhập full_name (Vòng lặp validation dùng biến cờ hiệu is_name_valid)
    3. Nhập base_salary (Vòng lặp validation dùng biến cờ hiệu is_salary_valid + try-except)
    4. Nhập kpi_score (Vòng lặp validation dùng biến cờ hiệu is_kpi_valid + try-except)
    5. Nhập attendance_rate (Vòng lặp validation dùng biến cờ hiệu is_attendance_valid + try-except)
    
    In Ho So Dien Tu va Log He Thong (Khong chua icon)
    
    Hỏi người dùng: "Tiep tuc nhap nhan vien khac? (y/n): "
    Nếu người dùng gõ khác 'y':
        is_system_running = False

In loi chao ket thuc.

'''

is_system_running = True

while is_system_running:
    print("\n" + "="*50)
    print("        TECHCORP - KIOSK HR TU PHUC VU        ")
    print("   (Vui long nhap thong tin theo huong dan)   ")
    print("="*50)

    is_id_valid = False
    employee_id = ""
    while not is_id_valid:
        employee_id = input("Nhap ma so nhan vien (Vi du: NV001): ").strip()
        if employee_id != "":
            is_id_valid = True
        else:
            print("Loi: Ma nhan vien khong duoc de trong. Vui long nhap lai!")

    is_name_valid = False
    full_name = ""
    while not is_name_valid:
        full_name = input("Nhap ho va ten nhan vien (Vi du: Nguyen Van A): ").strip()
        if full_name != "":
            is_name_valid = True
        else:
            print("Loi: Ho ten khong duoc de trong. Vui long nhap lai!")
    is_salary_valid = False
    base_salary = 0.0
    while not is_salary_valid:
        try:
            base_salary = float(input("Nhap muc luong co ban VND (Vi du: 15000000): "))
            if base_salary > 0:
                is_salary_valid = True
            else:
                print("Loi: Muc luong phai la mot so duong lon hon 0!")
        except ValueError:
            print("Loi: Dinh dang sai! Vui long nhap so tien hop le (khong chua chu hoac ky tu).")
    is_kpi_valid = False
    kpi_score = 0.0
    while not is_kpi_valid:
        try:
            kpi_score = float(input("Nhap diem KPI (Thang diem tu 1.0 den 5.0): "))
            if 1.0 <= kpi_score <= 5.0:
                is_kpi_valid = True
            else:
                print("Loi: Diem KPI khong hop le! Phai nam trong khoang tu 1.0 den 5.0.")
        except ValueError:
            print("Loi: Dinh dang sai! Vui long nhap so thap phan (Vi du: 4.2).")
    is_attendance_valid = False
    attendance_rate = 0.0
    while not is_attendance_valid:
        try:
            attendance_rate = float(input("Nhap ty le chuyen can % (Tu 0 den 100): "))
            if 0.0 <= attendance_rate <= 100.0:
                is_attendance_valid = True
            else:
                print("Loi: Ty le phan tram khong hop le! Phai tu 0 den 100.")
        except ValueError:
            print("Loi: Dinh dang sai! Vui long nhap mot con so cu the.")

  # Hồ sơ điện tử
    print("\n" + "-" * 15 + " HO SO NHAN SU DIEN TU " + "-" * 15)
    print(f" Ma nhan vien    : {employee_id}")
    print(f" Ho va ten       : {full_name.upper()}")
    print(f" Luong co ban    : {base_salary:,.0f} VND")
    print(f" Diem so KPI     : {kpi_score:.2f} / 5.0")
    print(f" Ty le chuyen can: {attendance_rate:.1f}%")
    print("-" * 53)

  # LOG
    print("[LOG HE THONG DU LIEU]")
    print(f" - Bien 'employee_id'    | Kieu du lieu: {type(employee_id)}")
    print(f" - Bien 'full_name'      | Kieu du lieu: {type(full_name)}")
    print(f" - Bien 'base_salary'    | Kieu du lieu: {type(base_salary)}")
    print(f" - Bien 'kpi_score'      | Kieu du lieu: {type(kpi_score)}")
    print(f" - Bien 'attendance_rate'| Kieu du lieu: {type(attendance_rate)}")
    print("=" * 53)

    user_choice = input("Tiep tuc nhap nhan vien khac? (y/n): ").strip().lower()
    if user_choice != 'y':
        is_system_running = False

print("\nCam on Quan ly da su dung he thong Kiosk HR Tu Phuc Vu. Phan mem da dong thanh cong!")