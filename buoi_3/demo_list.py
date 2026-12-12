danh_sach_diem_so = [9, 8, 0, 8, 0, 0]
print(f"Danh sach ban dau: {danh_sach_diem_so}")

# them phan tu
danh_sach_diem_so.append(10)
print(f"Danh sach sau them: {danh_sach_diem_so}")

danh_sach_diem_so.insert(0, 1000)
print(f"Danh sach sau them: {danh_sach_diem_so}")

# xoa phan tu
del danh_sach_diem_so[2]
print(f"Danh sach sau xoa del: {danh_sach_diem_so}")

danh_sach_diem_so.pop(3)
print(f"Danh sach sau xoa pop (xoa vi tri): {danh_sach_diem_so}")

danh_sach_diem_so.remove(0)
print(f"Danh sach sau xoa remove (xoa 1st exist gia tri): {danh_sach_diem_so}")

# cap nhat phan tu bat ky
danh_sach_diem_so[1] = 999
print(f"Danh sach sau cap nhat: {danh_sach_diem_so}")