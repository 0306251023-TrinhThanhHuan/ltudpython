import random

def may_chon():
    return random.choice(["keo", "bua", "bao"])
def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hoa"
    if(nguoi == "keo" and may == "bao") or (nguoi == "bao" and may == "bua") or (nguoi == "bua" and may == "keo"):
        return "Thắng"
    return "Thua"
nguoi = input("Ban chon gi(keo, bua, bao): ")
if nguoi not in ("keo", "bua", "bao"):
    print("Không hợp lệ")
lua_chon_may = may_chon()
ket_qua = xac_dinh_ket_qua(nguoi, lua_chon_may)
print(f"Máy chọn: {lua_chon_may}")
print(ket_qua)