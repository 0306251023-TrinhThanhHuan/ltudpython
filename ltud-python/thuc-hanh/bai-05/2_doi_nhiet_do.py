def doi_do_C_sang_do_F(do_C):
    return do_C * 9 / 5 + 32
do_C = float(input("Nhap do C: "))
do_F = doi_do_C_sang_do_F(do_C)
print(f"{do_F: .1f}")