so_dien = int(input("So dien tieu thu = "))

if so_dien < 0:
    print("Invalid input")
else:
    if 0 <= so_dien <= 50:
        don_gia = 1_800
        tong_tien = so_dien * don_gia
    elif 51 <= so_dien <= 100:
        don_gia = 2_000
        tong_tien = 50 * 1_800 + (so_dien - 50) * don_gia
    elif 101 <= so_dien <= 200:
        don_gia = 2_500
        tong_tien = 50 * 1_800 + 50 * 2_000 + (so_dien - 100) * don_gia
    else:
        don_gia = 3_000
        tong_tien = 50 * 1_800 + 50 * 2_000 + 100 * 2_500 + (so_dien - 200) * don_gia
        
    print(f"So dien tieu thu = {so_dien} kWh")
    print(f"Don gia = {don_gia:,} VND/kWh")
    print(f"Tong tien can tra = {tong_tien:,} VND")