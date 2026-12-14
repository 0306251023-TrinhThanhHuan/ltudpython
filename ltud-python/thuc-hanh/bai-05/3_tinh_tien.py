def tinh_tien(so_luong, don_gia=10000):
    return so_luong * don_gia
so_luong = int(input("Nhap so luong ne ban gi do oi: "))
don_gia = int(input("Nhap don gia cua mon do` do' dii: "))
tien_hang = tinh_tien(so_luong, don_gia)
print(tien_hang)