a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))
if a > 100 or b > 100 and a < 0 or b < 0:
    print("0 < a hoac b < 100")
boi_chung = max(a, b)
while boi_chung % a != 0 or boi_chung % b != 0:
    boi_chung += 1
print(f"Boi chung dau tien la: {boi_chung}")