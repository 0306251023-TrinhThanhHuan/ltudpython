da_hoc = int(input("Nhap so phut da hoc: "))
muc_tieu = int(input("Nhap muc tieu ban muon dat: "))

tinh_phan_tram = lambda da_hoc, muc_tieu: 100 if (da_hoc / muc_tieu) * 100 >= 100 else (da_hoc / muc_tieu) * 100

ket_qua = tinh_phan_tram(da_hoc, muc_tieu)
print(f"{ket_qua:.2f}%")