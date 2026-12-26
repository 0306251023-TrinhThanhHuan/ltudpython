m = int(input("Nhap muc tieu: "))
n = int(input("Nhap so luong n: "))
if n < 0:
    print("So luong n phai > 0")
else:
    so_gan_nhat = int(input("Nhap so thu 1: "))
    kc_nho_nhat = abs(so_gan_nhat - m)
    for i in range(2, n + 1):
        x = int(input(f"Nhap so thu {i}: "))
        kc = abs(x - m)
        if kc < kc_nho_nhat:
            kc_nho_nhat = kc
            so_gan_nhat = x
print(f"So gan nhat: {so_gan_nhat}")
print(f"Khoang cach nho nhat: {kc_nho_nhat}")