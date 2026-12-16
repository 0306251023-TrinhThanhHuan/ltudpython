def phan_tich_lo_hang(tong_so, so_loi):
    so_san_pham_dat = tong_so - so_loi
    ty_le_loi = (so_loi / tong_so) * 100
    dat_yeu_cau = ty_le_loi <= 5
    return so_san_pham_dat, ty_le_loi, dat_yeu_cau
tong_so = int(input("Nhap tong san pham: "))
so_loi = int(input("Nhap so don hang loi: "))
so_san_pham_dat, ty_le_loi, dat_yeu_cau = phan_tich_lo_hang(tong_so, so_loi)
print(so_san_pham_dat)
print(ty_le_loi)
print("Dat yeu cau" if dat_yeu_cau else "Khong dat yeu cau")
    