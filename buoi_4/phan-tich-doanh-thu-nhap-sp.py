import json
from openpyxl import Workbook


def nhap_du_lieu(kho):
    ten = input("Ten: ")
    von = int(input("Gia von: "))
    gia = int(input("Gia ban: "))
    so_luong = int(input("So luong: "))
    kho.append({
        "ten": ten,
        "gia_nhap": von,
        "gia_ban": gia,
        "so_luong": so_luong
    })
    return kho


def tinh_doanh_thu(kho):
    tong = {}
    for i in kho:
        tong[i["ten"]] = i["gia_ban"] * i["so_luong"]
    return tong 

def tong_chi_phi_nhap(kho):
    tong = {}
    for i in kho:
        tong[i["ten"]]= i["gia_nhap"] * i["so_luong"]
    return tong 

def loi_nhuan_tung_sp(kho):
    tong = {}
    
    for i in kho:
        tong[i["ten"]] = (i["gia_ban"] - i["gia_nhap"]) * i["so_luong"]
    return tong 

def tong_doanh_thu(kho):
    pass

def tong_loi_nhuan(kho):
    pass

def lai_nhieu_nhat(kho):
    pass

def luu_excel(kho):
    pass

def luu_json(kho):
    pass

def print_kho(kho):
    print(kho)
    print()

def switch_chon(chon, kho):
    match chon:
        case 0:
            return
        case 1:
            nhap_du_lieu(kho)
        case 2:
            tinh_doanh_thu(kho)
        case 3:
            tong_chi_phi_nhap(kho)
        case 4:
            loi_nhuan_tung_sp(kho)
        case 5:
            tong_doanh_thu(kho)
        case 6:
            tong_loi_nhuan(kho)
        case 7:
            lai_nhieu_nhat(kho)
        case 8:
            luu_excel(kho)
        case 9:
            luu_json(kho)
        case 10:
            print_kho(kho)
        case _:
            print("Error")
            return

def inMenu():
    print("0 - Thoat")
    print("1 - Nhap du lieu")
    print("2 - Tinh doanh thu")
    print("3 - Tinh tong chi phi nhap")
    print("4 - Tinh loi nhuan tung san pham")
    print("5 - Tinh tong doanh thu")
    print("6 - Tinh tong loi nhuan toan cua hang")
    print("7 - Tim san pham lai nhieu nhat")
    print("8 - Luu danh sach hang hoa vao excel")
    print("9 - Luu danh sach hang hoa vao json")
    print("10 - In kho")
    chon = int(input("Vui long chon command: "))
    return chon

if __name__ == "__main__":
    chon = -1
    kho = []
    
    while chon != 0:
        chon = inMenu()
        res = switch_chon(chon, kho)
        
    print("=============END=============")   