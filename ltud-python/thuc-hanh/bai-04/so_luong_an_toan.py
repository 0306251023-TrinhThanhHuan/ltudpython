try:
    so_luong = int(input("Nhap so luong: "))
except ValueError:
    print("Can nhap so nguyen")
except Exception:
    print("Cam on ban da tim ra loi cho chung toi")
else:
    if so_luong >= 0:
        print("Da nhan ",so_luong)
    else:
        print("So luong phai > 0")