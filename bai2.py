string = input("Nhập mảng: ")

arr = []
if string.strip() != "":
    for x in chuoi_nhap.split():
        arr.append(int(x))

if len(arr) == 0:
    print("Không có số lớn nhất")
else:
    n_max = max(arr)
    index = arr.index(n_max)
    
    print(f"Số lớn nhất: {n_max}")
    print(f"Vị trí: {index}")