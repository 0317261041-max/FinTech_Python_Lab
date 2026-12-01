import random
from datetime import datetime

print("\n=== MO PHONG KE HOACH HUU TRI ===")

von_ban_dau = float(input("Nhap so von ban dau (VND): "))

so_nam = int(input("Nhap so nam du kien nghi huu: "))

if von_ban_dau <= 0 or so_nam <= 0:                        # Kiem tra dieu kien
    print("Vui long nhap von va so nam lon hon 0!")

else:
    ngay_hien_tai = datetime.now()                         # Tinh ngay dao han

    nam_dao_han = ngay_hien_tai.year + so_nam
    thang = ngay_hien_tai.month
    ngay = ngay_hien_tai.day

    if thang == 2 and ngay == 29:                          # Xu ly nam nhuan
        ngay = 28

    ngay_dao_han = ngay_hien_tai.replace(year=nam_dao_han, month=thang, day=ngay)

    ket_qua = []

    for i in range(10):                                   # Tinh tai san
        tai_san = von_ban_dau

        for nam in range(so_nam):
            lai_suat = random.uniform(-0.02, 0.12)
            tai_san = tai_san * (1 + lai_suat)

        ket_qua.append(tai_san)
   
    thap_nhat = min(ket_qua)
    cao_nhat = max(ket_qua)

    print("\n=== BIEN LAI BAO CAO HUU TRI ===")          # Xuat ket qua

    print("Ngay lap ke hoach:",
          ngay_hien_tai.strftime("%d/%m/%Y"))

    print("Ngay dao han:",
          ngay_dao_han.strftime("%d/%m/%Y"))

    print("Von ban dau: {:,.0f} VND".format(von_ban_dau))

    print(f"So nam du kien nghi huu: {so_nam} nam")

    print("\n=== 10 KICH BAN THI TRUONG ===")

    for i, gia_tri in enumerate(ket_qua, 1):
        print("Kich ban {}: {:,.0f} VND".format(i, gia_tri))

    print("\n=== TONG KET ===")

    print("Tai san thap nhat: {:,.0f} VND".format(thap_nhat))
    print("Tai san cao nhat: {:,.0f} VND".format(cao_nhat))

    print("\n=== CAM ON DA SU DUNG ===")

