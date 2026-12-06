diem = float(input("Diem = "))

if 0 <= diem <= 10: 
    if diem < 5.0:
        xep_loai = "Yeu"
    elif 5.0 <= diem < 6.5:
        xep_loai = "Trung binh"
    elif 6.5 <= diem < 8.0:
        xep_loai = "Kha"
    elif 8.0 <= diem < 9.0:
        xep_loai = "Gioi"
    else:
        xep_loai = "Xuat sac"
        
    print(f"Hoc luc {xep_loai}") 
else:
    print("Invalid input")