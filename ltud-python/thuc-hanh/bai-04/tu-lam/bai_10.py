try:
    tuoi = int(input("Nhap so nguyen: "))
except ValueError:
    print("Can nhap so nguyen")
except Exception:
    print("Cam on ban da tim ra loi cho chung toi")
else:
    if tuoi < 0:
        print("Tuoi khong hop le")
    else:
        print("Chao ban, ban",tuoi, "tuoi")