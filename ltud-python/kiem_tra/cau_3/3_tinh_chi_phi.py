import hinh_hoc
try:
    a = float(input("Nhap canh 1: "))
    b = float(input("Nhap canh 2: "))
    c = float(input("Nhap canh 3: "))
    if hinh_hoc.la_tam_giac(a, b, c) == True:
        cv, dt = hinh_hoc.tinh_tam_giac(a, b, c)
        tong = hinh_hoc.tinh_chi_phi()
        print(hinh_hoc.tinh_tam_giac(a, b, c)) 
        print(hinh_hoc.tinh_chi_phi())
    else:
        print("Khong hop le")
except ValueError:
    print("Can nhap so thuc")