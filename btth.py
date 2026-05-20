
is_check = True;

while is_check:
    number_employee = int(input("Nhập số lượng nhân viên : "))
    
    for emp in range(number_employee):
        print(f"Nhân viên số {emp+1}")
        user_name = input("Tên nhân viên : ")
        working_days = int(input("Nhập số ngày đi làm: "))
        print("--- Thông tin nhân viên ----")
        print(f"Tên : {user_name}")
        print(f"Số ngày làm : {working_days}")
        status_employee = "Nhân viên chuyên cần tốt" if  working_days >= 20 else "Cần cải thiện chuyên cần" 
        print(f"{status_employee}")
        print("--------------------------------\n")

    is_want_to_enter_anothor= input("Tiếp tục chương trình ? (y/n): " ).strip().lower()
    if is_want_to_enter_anothor ==  "y":
        is_check = True
    else:
        is_check = False
        print("Chương trình trình kết thúc!!!")
        