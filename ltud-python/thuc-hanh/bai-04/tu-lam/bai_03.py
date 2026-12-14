try:
    nam = int(input("Nhap nam ban muon tinh: "))
except ValueError:
    print("Nam phai la so nguyen")
except Exception:
    print("Cam on ban da tim ra loi cho chung toi")
else:
    if nam < 1:
        print("Nam khong hop le")
    elif nam % 400 == 0 or nam & 4 == 0 and nam % 100 != 0:
        print("Nam nhuan")
    else:
        print("Nam khong nhuan")
    