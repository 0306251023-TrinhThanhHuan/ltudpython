C = int(input("Nhap nhiet do ban muon doi: "))
if C < 1 or C > 20:
    print("Chi nhap tu 1 den 20")
F = lambda F: C * (9 / 5) + 32
for i in map(range(C, 0, -1), F):
    print(i)
