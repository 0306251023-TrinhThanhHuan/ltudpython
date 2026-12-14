try:
    nhap = int(input("Nhap diem cua ban: "))
except ValueError:
    print("Can nhap so nguyen")
except Exception:
    print("Cam on ban da tim ra loi cho chung toi")
else:
    if nhap > 100 and nhap < 0:
        print("Khong hop le")
    elif nhap >= 90:
        print("Xuat sac")
    elif nhap >= 80:
        print("Gioi")
    elif nhap >= 70:
        print("Kha")
    elif nhap >= 50:
        print("Trung binh")
    else:
        print("Yeu")