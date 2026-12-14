try:
    so = int(input("Nhap mot so nguyen "))
except ValueError:
    print("Can phai nhap so nugyen!!!")
except Exception:
    print("Loi nay da nam ngoai du lieu cua chung toi")
else:
    if so % 2 == 0:
        print("Chan")
    else:
        print("Le") 