nhap = int(input("Nhap tien hang: "))
phi = 15000
if(nhap <= 0):
    print("Khong hop le")
if(nhap >= 200000):
    phi = 0
tong = 0
if(nhap >= 200000):
    tong += nhap
else:
    tong = nhap + 15000
print(f"Phi giao hang {phi} Tong tien phai tra {tong}")