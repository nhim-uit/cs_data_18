# Quan ly nhap hang trong kho
import json
from openpyxl import Workbook


def nhap_hang_moi(kho):
    ten_sp = input("Ten san pham: ")
    sl = int(input("So luong = "))
    gia = int(input("Gia = "))
    kho[ten_sp] = {
        "so_luong": sl,
        "gia": gia,
    }
    return kho
    


def cap_nhat(kho, ten_sp, sl, gia):
    kho[ten_sp] = {
        "so_luong": sl,
        "gia": gia
    }
    return kho
    

def inHang(kho):
    print("# DANH SACH HANG TRONG KHO")
    print("# TEN hang \t So luong \t Gia nhap \t Thanh tien")
    for k, v in kho.items():
        print(f"# {k} \t\t {v['so_luong']} \t\t {v['gia']} \t\t {v['so_luong'] * v['gia']:,}")
    print("# =========================================================")
    print(f"# Tong gia tri kho: {tinh_tong(kho):,} VND\n")


def tinh_tong(kho):
    tong = 0
    for v in kho.values():
        tong += v["so_luong"] * v["gia"]
    return tong


def luu_json(kho):
    file_name = "kho.json"
    
    with open(file_name, "w") as json_file:
        json.dump(kho, json_file)
    
    print("Luu file vao json thanh cong!")
    


def load_json():
    file_name = "kho.json"
    with open(file_name, "r") as f:
        data = json.load(f)
    print("Data tu file json:")
    inHang(data)


def luu_excel(kho):
    wb = Workbook()
    ws = wb.active
    ws.title = "Kho"
    headers = ["STT", "Ten san pham", "So luong", "Gia ban", "Thanh tien"]
    ws.append(headers)
    
    c = 1
    for k, v in kho.items():
        ws.append([c, k, v["so_luong"], v["gia"], v["so_luong"] * v["gia"]])
        c += 1
    
    wb.save("data.xlsx")
    print("Luu data vao file excel thanh cong!")


def inMenu():
    print("1 - Nhap hang moi")
    print("2 - Cap nhat hang hoa")
    print("3 - Hien thi danh sach hang hoa")
    print("4 - Tinh tong gia tri hang ton")
    print("5 - Luu vao file json")
    print("6 - Load tu file json")
    print("7 - Luu vao file excel")
    print("0 - Exit")
    chon = int(input("Vui long chon yeu cau 1-7: "))
    return chon


def switch_chon(chon, kho):
    match chon:
        case 1:
            nhap_hang_moi(kho)
        case 2:
            print("Vui long nhap thong tin moi: ")
            ten_sp = input("Ten san pham = ")
            sl = int(input("So luong = "))
            gia = int(input("Gia = "))
            cap_nhat(kho, ten_sp, sl, gia)
        case 3:
            inHang(kho)
        case 4:
            tong = tinh_tong(kho)
            print(f"Tong gia tri hang trong kho = {tong:,} VND")
        case 5:
            luu_json(kho)
        case 6:
            load_json()
        case 7:
            luu_excel(kho)
        case 0:
            return
        case _:
            print("Error")
            return


if __name__ == "__main__":
    chon = -1
    kho = {}
    
    while chon != 0:
        chon = inMenu()
        res = switch_chon(chon, kho)
        
    print("=============END=============")
                
        