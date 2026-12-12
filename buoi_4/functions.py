# remove an element in a list and return new list

# ten ham (input): user_remove
# tham so (input): the value will be removed
# ham xu ly gi (process): remove the value in list and return new list
# return ? (output): new list

def user_remove(ds, val):
    ds_new = ds.copy()
    while val in ds_new:
        ds_new.remove(val)   
    return ds_new

def tinh_tong(a, b):
    return a + b

def tinh_tong_ds(ds):
    tong = 0
    for i in ds:
        tong += i
    return tong

def demo1():
    print("Hello Cybersoft")
    
def demo2():
    print("Hello")
    

