try:
    thanh_vien = str(input("Ban co phai thanh vien khong(True)/False): "))
    tra_phi = str(input("Ban da tra phi chua(True)/False): "))
    quan_tri_vien = str(input("Ban co phai quan tri vien khong(True)/False): "))
    hop_le = {"True", "False"}
except ValueError:
    print("Du lieu khong hop le")
except Exception:
    print("Cam on ban da tim ra loi cho chung toi")
else:
    if thanh_vien not in hop_le or tra_phi not in hop_le or quan_tri_vien not in hop_le:
        print("Khong hop le")
    elif thanh_vien == "True" and tra_phi == "True" or quan_tri_vien == "True":
        print("Truy cap duoc phep")
    else:
        print("Truy cap khong duoc phep")
