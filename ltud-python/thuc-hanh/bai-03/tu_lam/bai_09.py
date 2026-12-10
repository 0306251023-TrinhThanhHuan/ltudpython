nhap_gio = int(input("Nhap gio ne: "))
if(nhap_gio <= 0):
    print("So gio khong hop le")
elif(nhap_gio == 1 or nhap_gio == 2):
    tinh = 5000
    print(tinh)
else:
    tong = 5000 + ((nhap_gio - 2) * 2000)
    print(tong) 