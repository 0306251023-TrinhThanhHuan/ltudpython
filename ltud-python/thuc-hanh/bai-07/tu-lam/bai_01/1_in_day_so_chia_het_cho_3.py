n = int(input("Nhap n bat ky: "))
if n < 0:
    print("n phai > 0")
co_so = False
for i in range(1, n + 1):
    if i % 3 == 0:
        if co_so:
            print(" ", end="")
        print(i, end="")
        co_so = True
if not co_so:
    print("Khong co")