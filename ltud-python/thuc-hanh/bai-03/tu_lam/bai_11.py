nhap_nam = int(input("Nhap nam di ne: "))
if(nhap_nam < 1):
    print("Nam khong hop le")
elif(nhap_nam % 400 == 0 or nhap_nam % 4 == 0 and nhap_nam % 100 != 0):
    print("Nam nhuan")
else:
    print("Khong phai nam nhuan")