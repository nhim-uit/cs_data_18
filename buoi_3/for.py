ds = ["An", "Anh", "Binh", "Cuong", "Chi"]
res = []

for i in ds:
    if i[0] == "A":
        res.append(i)

print(res)
print([i for i in ds if i[0] == "A"])