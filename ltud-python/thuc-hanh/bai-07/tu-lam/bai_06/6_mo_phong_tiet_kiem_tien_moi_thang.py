muc_tieu = int(input("Nhap so tien muc tieu ban dat ra: "))
co_dinh = int(input("Nhap so tien co dinh moi thang ban duoc: "))
if muc_tieu < 0 or co_dinh < 0:
    print("muc tieu hoac tien co dinh phai > 0" )
so_thang_dat_duoc_muc_tieu = 0
so_tien = 0
while so_tien < muc_tieu:
    so_tien += co_dinh
    so_thang_dat_duoc_muc_tieu += 1
print(f"So thang dat duoc muc tieu: {so_thang_dat_duoc_muc_tieu}")
print(f"So tien khi dat duoc muc tieu: {so_tien}")