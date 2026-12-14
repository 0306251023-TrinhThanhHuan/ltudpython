try:
    a = float(input("Nhap a: "))
    b = float(input("Nhap b: "))
    c = float(input("Nhap c: "))
except ValueError:
    print("Can nhap so")
except Exception:
    print("Cam on ban da tim ra loi cho chung toi")
else:
    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        if a == b == c:
            print("Tam giac deu")
        elif a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2:
            print("Tam giac vuong")
        elif a == b or a == c or b == c:
            print("Tam giac can")
        elif abs(a*a + b*b - c*c) < 1e-9:
            print("Tam giac vuong can")
        else:
            print("Tam giac thuong")
    else:
        print("Khong hop le")