import math
def la_tam_giac(a, b, c):
    if a + b > c and a + c > b and b + c > a and a > 0 and b > 0 and c > 0:
        return True
    else:
        return False
def tinh_tam_giac(a, b, c):
    chu_vi = a + b + c
    nua_chu_vi = chu_vi / 2
    dien_tich = math.sqrt(nua_chu_vi * (nua_chu_vi - a) * (nua_chu_vi - b) * (nua_chu_vi - c))
    return chu_vi, dien_tich
def tinh_chi_phi(chu_vi, dien_tich, gia_rao=50000, gia_co=80000):
    tien_chu_vi = chu_vi * gia_rao
    tien_dien_tich = dien_tich * gia_co
    tong_tien = tien_chu_vi + tien_dien_tich
    return tong_tien