atm_vault_balance = 50000000 
user_account_balance = 10000000


def check_space(prompt):
    while True:
        value = input (prompt)
        if len(value) == 0:
            print ("Không được để trống!")
        else:
            return value

def change_into_int(prompt):
    while True:
        value = check_space(prompt)
        if value.isdigit() == True:
            value = int(value)
            if value > 0:
                return value
            else:
                print ("Dữ liệu phải lớn hơn 0!")
        else:
            print ("Dữ liệu đầu vào không hợp lệ!")


def display_balances():
    print ("--- SỐ DƯ TÀI KHOẢN ---")
    print (f"Tài khoản của bạn: {user_account_balance:,} VND")
    print (f"Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money():
    global user_account_balance
    print ("--- NẠP TIỀN ---")
    money_add = change_into_int("Nhập số tiền muốn nạp: ")
    user_account_balance += money_add
    print  (f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")


def execute_withdrawal():
    global user_account_balance
    global atm_vault_balance
    print ("--- RÚT TIỀN ---")
    money_withdraw = change_into_int("Nhập số tiền cần rút: ")
    if money_withdraw > atm_vault_balance:
        print ("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
    else:
        print ("Giao dịch đang xử lý...")
        fee = 1100
        total_money = money_withdraw + fee
        user_account_balance -= total_money
        print (f"Phí giao dịch: {fee:,} VND")
        print (f"Bạn đã rút thành công {money_withdraw:,} VND")
        print (f"Số dư tài khoản còn lại: {user_account_balance:,} VND")


def main():
    while True:
        print ("""
            ============= SMART ATM =============
        1. Xem số dư
        2. Nạp tiền
        3. Rút tiền
        4. Kết thúc giao dịch
        =====================================""")
        choice = input ("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                display_balances()
            case "2":
                deposit_money()   
            case "3":
                execute_withdrawal()
            case "4":
                print ("Thoát chương trình!")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")

main()