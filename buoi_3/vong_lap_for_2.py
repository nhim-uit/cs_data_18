import random

day_so = [random.randint(1, 40) for i in range(5)]

# for i in range(len(day_so)):
#     print(day_so[i])

print(day_so)

# for n in day_so:
#     print(n) 

so_chan = 0
loai_so = []


# enumerate
for i, so in enumerate(day_so):
    if so % 2 == 0:
        loai_so.insert(i, "chan")
    else:
        loai_so.insert(i, "le")
        
print(loai_so)