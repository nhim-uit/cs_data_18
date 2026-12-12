def find_pos(kWh, level):
    for i in range(1, len(level)):
        if level[i-1] < kWh <= level[i]:
            pos = i - 1
            return pos
        else:
            pos = 3
    return pos



def tinh_tien(kWh):
    level = [0, 50, 100, 200]
    so_tien = [1_800, 2_000, 2_500, 3_000]
    pos = find_pos(kWh, level)
    tien = 0

    while pos >= 0:
        can_tinh = kWh - level[pos]
        tien += can_tinh * so_tien[pos]
        kWh = level[pos]
        pos -= 1
    return tien   
        
        

if __name__ == "__main__":
    kWh = int(input("kWh = "))
    print(f"{tinh_tien(kWh):,} VND")