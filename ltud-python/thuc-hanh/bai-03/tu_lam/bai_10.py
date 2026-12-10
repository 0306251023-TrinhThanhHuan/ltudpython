nhap_diem = float(input("Nhap diem ne: "))
if(nhap_diem < 0 or nhap_diem > 100):
    print("Diem khong hop le")
elif(nhap_diem >=90):
    print("Xuat sac")
elif(nhap_diem >= 80):
    print("Gioi")
elif(nhap_diem >= 70):
    print("Kha")
elif(nhap_diem >= 50):
    print("Trung binh")
else:
    print("Yeu")
