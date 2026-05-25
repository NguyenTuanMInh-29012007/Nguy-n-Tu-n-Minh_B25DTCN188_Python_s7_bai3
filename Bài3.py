# input: cho người dùng chọn menu chức năng trong chức năng thì hiển thị dữ liệu gốc, in báo cáo, tìm kiếm
# tìm kiếm thì cho người dùng nhập mã tìm kiếm và xử lý dữ liệu bên trong
# output: hiển thị ra các kết quả trong các chức năng và validate nhập trống và format đúgn định dạng theo đề bài



raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "


while True:
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    choice = int(input("Nhập lựa chọn của bạn: "))

    match choice:
        case 1:
            print(raw_data)
        case 2:
            employee_list = raw_data.split("|")
            
            print("-------------------------- BÁO CÁO NHÂN SỰ ---------------------------")
            print("|ID       | Họ Tên              | Phòng ban        | Phone           |")
            print("----------------------------------------------------------------------")

            for emp in employee_list:
                parts = emp.split(";")

                emp_id = parts[0].strip().upper()
                emp_name = parts[1].strip().title()
                emp_work = parts[3].strip().upper()
                emp_phone = parts[2].strip()

                emp_phone = emp_phone.replace("-", "")
                if emp_phone.isdigit():
                    new_phone = "******" + emp_phone[-4:]
                else:
                    new_phone = "Invalid Format"
                
                print(f"|{emp_id}  | {emp_name}        | {emp_work}             | {new_phone}       |")
                print("---------------------------------------------------------------------------")
        case 3:
            input_find_id = input("Nhập MÃ nhân viên cần tìm kiếm: ").strip().upper()

            employee_list = raw_data.split("|")

            found = False

            for emp in employee_list:
                parts = emp.split(";")

                emp_id = parts[0].strip().upper()
                emp_name = parts[1].strip().title()
                emp_work = parts[3].strip().upper()
                emp_phone = parts[2].strip()

                emp_phone = emp_phone.replace("-", "")
                if emp_phone.isdigit():
                    new_phone = "******" + emp_phone[-4:]
                else:
                    new_phone = "Invalid Format"


                if input_find_id == emp_id:
                    found = True

                    print("ID: ", input_find_id)
                    print("Họ Tên: ", emp_name)
                    print("Phòng ban: ", emp_work)
                    print("Số điện thoại: ", new_phone)


            if found == False:
                print("Không tìm thấy nhân viên với MÃ bạn vừa nhập!")

        case 4:
            print("Thoát chương trình...")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng chọn (1-4): ")