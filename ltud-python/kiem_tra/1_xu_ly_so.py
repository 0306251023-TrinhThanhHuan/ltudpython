try:
    nhap = int(input("Nhap n: "))
    if nhap > 999 or nhap < 100:
        print("Du lieu khong hop le")
    else:
        nhap_ban_dau = nhap
        tam = 0
        t1 = 0 
        t2 = 0
        so_dao_nguoc = 0
        tong_ba_chu_so = 0
        tong_lap_phuong = 0
        tam = nhap % 10
        nhap //= 10
        t1 = tam
        tam = nhap % 10
        nhap //= 10
        t2 = tam
        tam = nhap % 10
        so_dao_nguoc = t1 * 100 + t2 * 10 + tam
        tong_ba_chu_so = t1 + t2 + tam
        tong_lap_phuong = t1*t1*t1 + t2*t2*t2 + tam*tam*tam
        print(so_dao_nguoc)
        print(tong_ba_chu_so)
        if so_dao_nguoc == nhap_ban_dau:
            print("True") 
        else:
            print("False")
        if nhap_ban_dau == tong_lap_phuong:
            print("True")
        else:
            print("False")
except ValueError:
    print("Du lieu khong hop le")