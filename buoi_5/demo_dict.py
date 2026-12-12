danh_sach = ["Power BI", "Excel", "SQL", "Python"]

for i, phan_tu in enumerate(danh_sach):
    if phan_tu == "Power BI":
        print(i)

# Complexity: O(n) => Dung list
# Complexity: O(1) => Dung dictionary

danh_sach = {
    "Excel": 0,
    "SQL": 1,
    "Python": 2,
    "Power BI": 3,
}

print(danh_sach["Power BI"])
