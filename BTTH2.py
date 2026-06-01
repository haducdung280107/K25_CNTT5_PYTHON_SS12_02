saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]
while True:
    print("===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    choise=input("mời nhập lựa chọn của bạn (1-7): ").strip()
    if not choise.isdigit():
        print("lựa chọn không hợp lệ")
        continue
    choise=int(choise)
    if choise <1 or choise >7:
        print("lựa chọn không hợp lệ")
        continue
    if choise==1:
        print("Danh sách sổ tiết kiệm:")
        if len(saving_accounts)==0:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            stt=0
            for item in saving_accounts:
                list_id=item["account_id"]
                list_name=item["customer_name"]
                list_balance=item["balance"]
                list_term_months=item["term_months"]
                list_interest_rate=item["interest_rate"]
                list_status=item["status"]
                stt+=1
                print(f"{stt}. Mã sổ:{list_id} | Khánh hàng:{list_name} | Số tiền gửi:{list_balance} | Kỳ hạn:{list_term_months} | Lãi suất:{list_interest_rate} | Trạng thái:{list_status} ")
    elif choise==2:
        new_id_accounts=input("mời nhập mã sổ tiết kiểm mới: ").strip().upper()
        flag=1
        for item in saving_accounts:
            if new_id_accounts==item["account_id"]:
                print("Mã sổ tiết kiệm không được trùng !!!")
                flag=0
                break
        if flag==1:
            while True:
                new_name_accounts=input("mời nhập tên khánh hàng: ").strip()
                if len(new_name_accounts)==0:
                    print("tên khánh hàng không được để trống")
                else:
                    break
            while True:
                try:
                    new_balance=int(input("mời nhập số tiền gửi vào : "))
                    if new_balance<=0:
                        print("số tiền gửi phải là số nguyên dương")
                    else:
                        break
                except ValueError:
                    print("Vui lòng nhập số nguyên hợp lệ")
            while True:
                try:
                    new_term_months=int(input("mời nhập kỳ hạn muốn gửi : "))
                    if new_term_months<=0:
                        print("Kỳ hạn muốn gửi tiền phải là số nguyên dương")
                    else:
                        break
                except ValueError:
                    print("Vui lòng nhập số nguyên hợp lệ")
            while True:
                try:
                    new_interest_rate=float(input("mời nhập lãi xuất hàng năm: "))
                    if new_interest_rate <= 0:
                        print("lãi xuất hàng năm phải là sô thực lớn hơn 0")
                    else:
                        break
                except ValueError:
                    print("Vui lòng nhập số thực hợp lệ")
            for item in saving_accounts:       
                new_status=item["status"]
            new_saving_accounts={
                "account_id":new_id_accounts,
                "customer_name":new_name_accounts,
                "balance":new_balance,
                "term_months":new_term_months,
                "interest_rate":new_interest_rate,
                "status":new_status
            }
            saving_accounts.append(new_saving_accounts)
    elif choise==3:
        update_id_accounts=input("mời nhập mã sổ cần cập nhật ").strip().upper()
        flag=1
        for item in saving_accounts:
            if update_id_accounts==item["account_id"]:
                if item["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    break
                if item["status"]=="active":
                    while True:
                        update_name_accounts=input("mời nhập tên khánh hàng: ").strip()
                        if len(update_name_accounts)==0:
                            print("tên khánh hàng không được để trống")
                        else:
                            break
                    while True:
                        try:
                            update_balance=int(input("mời nhập số tiền gửi vào : "))
                            if update_balance<=0:
                                print("số tiền gửi phải là số nguyên dương")
                            else:
                                break
                        except ValueError:
                            print("Vui lòng nhập số nguyên hợp lệ")
                    while True:
                        try:
                            update_term_months=int(input("mời nhập kỳ hạn muốn gửi : "))
                            if update_term_months<=0:
                                print("Kỳ hạn muốn gửi tiền phải là số nguyên dương")
                            else:
                                break
                        except ValueError:
                            print("Vui lòng nhập số nguyên hợp lệ")
                    
                    while True:
                        try:
                            update_interest_rate=float(input("mời nhập lãi xuất hàng năm: "))
                            if update_interest_rate <= 0:
                                print("lãi xuất hàng năm phải là sô thực lớn hơn 0")
                            else:
                                break
                        except ValueError:
                            print("Vui lòng nhập số thực hợp lệ")
                    item["account_id"]=update_id_accounts
                    item["customer_name"]=update_name_accounts
                    item["balance"]=update_balance
                    item["term_months"]=update_term_months
                    item["interest_rate"]=update_interest_rate
                    flag=0
                    break
                break
        if flag==1:
            print("Không tìm thấy mã sổ tiết kiệm!")
    elif choise==4:
        settlement_accounts=input("mời nhập mã sổ tiết kiệm cần tất toán: ").strip().upper()
        flag=1
        for item in saving_accounts:
            if settlement_accounts==item["account_id"]:
                item["status"]="closed"
                flag=0
                break
        if flag==1:
            print("Không tìm thấy mã sổ tiết kiệm!")
    elif choise==5:
        interest_id=input("mời nhập mã sổ cần tính lãi: ").strip().upper()
        flag=1
        for item in saving_accounts:
            if interest_id==item["account_id"]:
                if item["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                elif item["status"]=="active":
                    money_interest=item["balance"]*item["interest_rate"]/100*item["term_months"]/12
                    sum_money=money_interest+item["balance"]
                    print(f"Tiền lãi dự kiến là:{money_interest}")
                    print(f"Tổng tiền nhận khi đến hạn là:{sum_money}")
                    flag=0
                    break
                break
        if flag==1:
            print("Không tìm thấy mã sổ tiết kiệm!")
    elif choise==6:
        check_accounts=input("mời nhập mã số tiết kiệm cần kiểm tra: ").strip().upper()
        flag=1
        for item in saving_accounts:
            if check_accounts==item["account_id"]:
                if item["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                elif item["status"]=="active":
                    if item["term_months"]>0:
                        sending_month=int(input("mời nhập số tháng thực gửi: "))
                        actually_receive=item["balance"]*(0.005*item["interest_rate"])/100*item["term_months"]*sending_month/12
                        sum_actually_receive=actually_receive+item["balance"]
                        print(f"Tiền lãi dự kiến là:{actually_receive}")
                        print(f"Tổng tiền nhận khi đến hạn là:{sum_actually_receive}")
                        flag=0
                        break
                    break
                break
        if flag==1:
            print("Không tìm thấy mã sổ tiết kiệm!")
    elif choise==7:
        print("thoát chương trình")
        break       





