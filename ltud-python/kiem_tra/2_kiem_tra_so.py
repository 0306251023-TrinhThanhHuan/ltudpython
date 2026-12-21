import math
def la_so_chinh_phuong(n):
    if math.sqrt(n) == math.pow(n,2):
        print("True")
    else:
        print("False")
def la_so_nguyen_to(n=2):
    if n < 2 or n > 100:
        print("False")
    elif n == 2 and n == 3 and n == 5 and n == 7:
        print("True")
    elif n % 2 == 0 or n % 3 == 0 or n % 5 == 0 or n % 7 == 0:
        print("False")
    else:
        print("True")
try:
    nhap = int(input("Nhap n: "))
    n = la_so_chinh_phuong(nhap)
    n = la_so_nguyen_to(nhap)

except ValueError:
    print("Nhap so nguyen")