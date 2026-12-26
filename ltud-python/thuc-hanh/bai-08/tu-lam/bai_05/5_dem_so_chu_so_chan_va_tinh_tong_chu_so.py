def thong_ke_chu_so(n):
    if n == 0:
        return 1, 0
    dem = 0
    tong = 0
    while n > 0:
        tam = n % 10
        if tam % 2 ==0:
            dem += 1
        tong += tam
        n //= 10
    return dem, tong
n = int(input("Nhap n: "))
dem, tong = thong_ke_chu_so(n)
print(dem)
print(tong)
