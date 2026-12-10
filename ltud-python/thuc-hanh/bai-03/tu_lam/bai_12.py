nhap_diem = int(input("Nhap diem tong ket: "))
nhap_buoi_vang = int(input("Nhap so buoi vang: "))
if(nhap_diem < 0 or nhap_diem > 10 or nhap_buoi_vang < 0 ):
    print("Du lieu khong hop le")
elif(nhap_diem >= 9 and nhap_buoi_vang == 0):
    print("Hoc bong A")
elif(nhap_diem >= 8 and nhap_buoi_vang <= 1):
    print("Hoc bong B")
else:
    print("Chua dat")