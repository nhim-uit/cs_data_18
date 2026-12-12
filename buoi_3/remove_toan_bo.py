danh_sach = [9, 8, 0, 8]
print(f"Ban dau: {danh_sach}")

danh_sach.remove(8)
print(f"Sau xoa: {danh_sach}")

# shallow copy
c = danh_sach
print(f"before shallow copy {danh_sach}")
c.remove(9)
print(f"after shallow copy and remove: {danh_sach} {c}")

# deep copy
print(f"before deep copy {danh_sach}")
b = danh_sach.copy()
b.remove(0)

print(f"after deep copy and remove: {danh_sach} {b}")