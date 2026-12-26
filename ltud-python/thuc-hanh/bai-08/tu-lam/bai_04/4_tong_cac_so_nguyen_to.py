import math
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True
n = int(input("Nhap so luong n: "))
tong = 0
if n < 0 or n > 1000:
    print("So luong phai tu 1-1000")
else:
    for i in range(2, n + 1):
        if la_so_nguyen_to(i):
            tong += i
    print(f"So luong da nhap: {n}")
    print(f"Tong cac so nguyen to la: {tong}")