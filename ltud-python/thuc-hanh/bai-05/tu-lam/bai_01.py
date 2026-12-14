def tinh_diem_trung_binh(diem1: float, diem2: float, diem3: float):
     tbc = (diem1 + diem2 + diem3) / 3
     return tbc
def du_dieu_kien(diem1: float, diem2: float, diem3: float):
    if diem1 >=5 and diem2 >= 5 and diem3 >= 5:
        return True
    else:
        return False
diem1 = float(input("Nhap diem bai kiem tra thu nhat: "))
diem2 = float(input("Nhap diem bai kiem tra thu hai: "))
diem3 = float(input("Nhap diem bai kiem tra thu ba: "))
diem_trung_binh = tinh_diem_trung_binh(diem1, diem2, diem3)
dieu_kien = du_dieu_kien(diem1, diem2, diem3)

if 0 < diem1 < 10 and 0 < diem2 < 10 and 0 < diem3 < 10:
    print(diem_trung_binh)
    if diem_trung_binh >= 5:
        print("Dat")
    else:
        print("Chua dat")