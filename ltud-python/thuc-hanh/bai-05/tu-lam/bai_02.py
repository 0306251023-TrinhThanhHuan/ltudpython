def tinh_gia_ve(tuoi, gia_goc = 80000):
    if tuoi < 0:
        print("Tuoi khong hop le")
    else:
        if tuoi < 12:
            tien_phai_tra = gia_goc - gia_goc * 0.5
        elif tuoi >= 60:
            tien_phai_tra = gia_goc - gia_goc * 0.3
        else:
            tien_phai_tra = gia_goc
        return int(tien_phai_tra)
tuoi = int(input("Nhap tuoi cua ban nhe: "))
gia_goc_moi = int(input("Nhap gia goc moi: "))
gia_goc = tinh_gia_ve(tuoi)
gia_moi = tinh_gia_ve(gia_goc = gia_goc_moi, tuoi = tuoi)
print("Gia mac dinh", gia_goc)
print("Gia moi", gia_moi)

    
    

