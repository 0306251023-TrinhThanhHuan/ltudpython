try:
    tuoi = int(input("Nhap tuoi cua ban "))
except ValueError:
    print("Ban can nhap so nguyen (vi du: 1 2 3 4 5 )")
except Exception:
    print("Cam on ban da tim ra loi cho chung toi")
else:
    if tuoi < 0:
        print("Tuoi phai > 0")
    elif tuoi >= 18:
        print("Truong thanh")
    else:
        print("Chua truong thanh")