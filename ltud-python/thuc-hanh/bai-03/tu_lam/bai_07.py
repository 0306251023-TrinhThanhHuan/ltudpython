tuoi = int(input("Nhap tuoi: "))
if(tuoi < 0):
    print("Tuoi khong hop le")
elif (tuoi >= 0 and tuoi <= 5 or tuoi >= 65):
    print("Ve uu tien")
else: 
    print("Ve thuong")