from functions import user_remove, tinh_tong, tinh_tong_ds, demo1, demo2
from values import a, b, ds

print(tinh_tong(a, b))
print(tinh_tong_ds(ds))

ds_new = user_remove(ds, 3)
print(ds)
print(ds_new)

demo1()
demo2()