n = int(input("Nhap so luong nhiet do muon doi: "))
if n < 1 or n > 20:
    print("Chi nhap tu 1 den 20")
else:
    F = lambda c: c * 9 / 5 + 32
    for stt, f in enumerate(map(F, range(0, n * 5, 5)), start = 1):
        print(f"{stt} {f:.1f}")