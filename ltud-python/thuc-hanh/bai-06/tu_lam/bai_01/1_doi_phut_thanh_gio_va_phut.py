import thoi_gian
tong_phut = int(input("Nhap tong phut muon doi: "))
if tong_phut < 0:
    print("Tong phut phai > 0")
gio, phut_le = thoi_gian.tach_gio_phut(tong_phut)
print(gio)
print(phut_le)