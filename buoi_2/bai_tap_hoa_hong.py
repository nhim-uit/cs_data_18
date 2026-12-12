from openpyxl import Workbook


def calc(doanh_so):
    if doanh_so < 5_000_000:
        print("Hieu suat thap - Can cai thien")
        
    if doanh_so < 10_000_000:
        r = 0
    elif 10_000_000 <= doanh_so < 30_000_000:
        r = .05
    elif 30_000_000 <= doanh_so < 50_000_000:
        r = .1
    else:
        r = .15

    thuong = doanh_so * r
    thuong_them = 0

    if doanh_so > 50_000_000:
        thuong_them = 2_000_000

    return r, thuong, thuong_them, doanh_so + thuong + thuong_them

def print_out(name, doanh_so, r, thuong, thuong_them, tong_thu_nhap):
    print("===== BAO CAO HOA HONG NHAN VIEN =====")
    print(f"Ten nhan viet: {name}")
    print(f"Doanh so: {doanh_so:,} VND")
    print(f"Hoa hong (%): {r*100:.0f}%")
    print(f"Tien hoa hong: {thuong:,.0f} VND")
    print(f"Thuong them: {thuong_them:,} VND")
    print(f"Tong thu nhap: {tong_thu_nhap:,.0f} VND")
    
if __name__ == "__main__":
    # Create a workbook
    wb = Workbook()

    # Select the active worksheet
    ws = wb.active
    ws.title = "Doanh so"
    
    headers = ["STT", "Ten nhan vien", "Doanh so", "Ty le (%)", "Hoa hong", "Thuong", "Tong thu nhap"]
    ws.append(headers)
    i = 1
    
    run = ""
    while run != "No":   
        name = input("Ten nhan vien = ")
        doanh_so = int(input("Doanh so ban hang = "))
        r, thuong, thuong_them, tong_thu_nhap = calc(doanh_so)
        print_out(name, doanh_so, r, thuong, thuong_them, tong_thu_nhap)
        row = [i, name, doanh_so, r, thuong, thuong_them, tong_thu_nhap]
        ws.append(row)
        i += 1
        run = input("Nhap nhan vien? (Yes/No) ")
    print("===== END ======")
    wb.save("nhanvien.xlsx")
    