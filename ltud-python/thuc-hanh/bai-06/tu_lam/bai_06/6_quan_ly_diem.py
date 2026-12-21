from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai

d1 = float(input("Nhap diem mon thu nhat: "))
d2 = float(input("Nhap diem mon thu hai: "))
d3 = float(input("Nhap diem mon thu ba: "))

dtb = tinh_trung_binh(d1, d2, d3)
print(f"{dtb:.2f}")
print(xep_loai(dtb))