try:
    a = int(input("Nhap canh a: "))
    b = int(input("Nhap canh b: "))
    c = int(input("Nhap canh c: "))
except ValueError:
    print("Can nhap so")
except Exception:
    print("Cam on ban da tim ra loi cho chung toi")
else:
    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        print("Hop le")
    else:
        print("Khong hop le")