try:
    a = float(input("Nhap a: "))
    b = float(input("Nhap b: "))
    c = float(input("Nhap c: "))
except ValueError:
    print("Can nhap so")
else:
    tong = a + b + c
    trung_binh = tong / 3
    print(trung_binh)
