# cho nguoi dung nhap ma san pham, ten san pham, phi san xuat, phi van chuyen
# luu vao file excel

from openpyxl import Workbook, load_workbook
import os


def init_wb():
    # Buoc 1: tao workbook
    wb = Workbook()

    # Buoc 2: di tim sheet dang hoat dong trong workbook
    ws = wb.active

    # Buoc 3: dat ten cho worksheet
    ws.title = "Products"
    
    # Tao cac ten cot: Headers
    headers = ["Ma san pham", "Ten", "Phi san xuat", "Phi van chuyen"]

    # Them cac cot vao trong sheet dang hoat dong
    ws.append(headers)    
    
    return wb, ws    


def read_workbook(file_name):
    wb = load_workbook(file_name)
    ws = wb.active
    return wb, ws
    

if __name__ == "__main__":
    file_name = "production_information.xlsx"
    if os.path.exists(file_name):
        wb, ws = read_workbook(file_name)
    else:
        wb, ws = init_wb()

    r = -1

    while r != 0:
        ma_sp = input("Ma san pham: ")
        ten_sp = input("Ten san pham: ")
        phi_sx = int(input("Phi san xuat: "))
        phi_van_chuyen = int(input("Phi van chuyen: "))
        
        ws.append([ma_sp, ten_sp, phi_sx, phi_van_chuyen])

        r = int(input("Continue? 1 or 0: "))

    wb.save("production_information.xlsx")