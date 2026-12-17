atm_db = {
    "112233": {"pin": "1234", "balance": 5000000},
    "998877": {"pin": "0000", "balance": 150000},
}


def run_atm():
    print("=== CHÀO MỪNG ĐẾN VỚI HỆ THỐNG ATM ===")

    # 1. Yêu cầu nhập Số tài khoản và mã PIN
    account_number = input("Nhập số tài khoản: ").strip()
    pin = input("Nhập mã PIN: ").strip()

    # 2. Kiểm tra STK tồn tại và mã PIN đúng
    account = atm_db.get(account_number)
    if account is None or account["pin"] != pin:
        print(" Lỗi: Số tài khoản không tồn tại hoặc mã PIN không đúng.")
        return

    current_balance = account["balance"]
    print(f"\n Đăng nhập thành công! Số dư hiện tại: {current_balance:,} VND")

    # 3. Yêu cầu nhập số tiền cần rút
    raw_amount = input("Nhập số tiền cần rút (VND): ").strip().replace(",", "").replace(".", "")
    if not raw_amount.isdigit():
        print(" Lỗi: Vui lòng nhập số tiền hợp lệ.")
        return

    amount = int(raw_amount)

    # 4. Kiểm tra điều kiện rút tiền:
    # - Lớn hơn 0
    # - Là bội số của 50,000
    # - Nhỏ hơn hoặc bằng số dư hiện tại
    if amount <= 0:
        print(" Lỗi: Số tiền rút phải lớn hơn 0.")
        return

    if amount % 50000 != 0:
        print(" Lỗi: Số tiền rút phải là bội số của 50,000 VND.")
        return

    if amount > current_balance:
        print(" Lỗi: Số dư không đủ để thực hiện giao dịch.")
        return

    # 5. Trừ tiền trong atm_db và in biên lai
    account["balance"] -= amount

    print("\n" + "=" * 36)
    print("         BIÊN LAI GIAO DỊCH ATM")
    print("=" * 36)
    print(f"Số tài khoản : {account_number}")
    print(f"Số tiền rút  : {amount:,} VND")
    print(f"Số dư mới    : {account['balance']:,} VND")
    print("=" * 36)
    print("Cảm ơn quý khách đã sử dụng dịch vụ!")


if __name__ == "__main__":
    run_atm()
