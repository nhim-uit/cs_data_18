from openpyxl import Workbook

def calc_muc_giam(so_luong):
    if so_luong < 10:
        return 0
    elif 10 <= so_luong <= 20:
        return .05
    elif 21 <= so_luong <= 50:
        return .1
    else:
        return .15
    
def calc_tien_giam(tong_tien_sau_giam):
    if tong_tien_sau_giam > 10_000_000:
        return 200_000
    return 0

def print_end(ten_sp, don_gia, so_luong, tong_tien_truoc_giam, muc_giam, tien_giam, thanh_tien):
    print("========== HOA DON THANH TOAN =========")
    print(f"San pham: {ten_sp}") 
    print(f"Don gia: {don_gia:,.0f} VND")
    print(f"So luong: {so_luong}")
    print(f"Tong tien truoc giam: {tong_tien_truoc_giam:,.0f} VND")
    print(f"Muc giam (%): {muc_giam*100:.0f}")
    print(f"Tien giam: {tien_giam:,}")
    print(f"=> Thanh tien phai tra: {thanh_tien:,.0f}")
    print(f"======================================")

if __name__ == "__main__":
    wb = Workbook()
    ws = wb.active
    ws.title= "HOA DON THANH TOAN"
    headers = ["STT", "Ten SP", "Don gia", "SL", "Tong tien truoc giam", "Muc giam (%)", "Tien giam", "Thanh tien"]
    ws.append(headers)
    i = 1
    
    command = ""
    
    while command != "exit":
        ten_sp = input("Ten san pham: ")
        don_gia = float(input("Don gia: "))
        so_luong = int(input("So luong: "))
        tong_tien_truoc_giam = don_gia * so_luong
        muc_giam = calc_muc_giam(so_luong)
        tien_giam = calc_tien_giam((1 - muc_giam) * tong_tien_truoc_giam)
        thanh_tien = tong_tien_truoc_giam * (1 - muc_giam) - tien_giam
        print_end(ten_sp, don_gia, so_luong, tong_tien_truoc_giam, muc_giam, tien_giam, thanh_tien)
        
        row = [i, ten_sp, don_gia, so_luong, tong_tien_truoc_giam, muc_giam, tien_giam, thanh_tien]
        ws.append(row)
        i += 1
        
        command = input("Nhap san pham (yes or exit): ")
    print("=================END==================")
    wb.save("hoa_don.xlsx")
    
    