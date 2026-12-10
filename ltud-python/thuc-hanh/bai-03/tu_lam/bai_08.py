nhap_a_ne = int(input("Nhap a: "))
nhap_b_ne = int(input("Nhap b: "))

if(nhap_a_ne > nhap_b_ne):
    tinh = float(nhap_a_ne) / float(nhap_b_ne)
    print("Ket qua: ",tinh)
elif(nhap_b_ne > nhap_a_ne):
    tinh = nhap_a_ne / nhap_b_ne
    print("Ket qua: ",tinh)
else:
    print("Khong chia duoc")