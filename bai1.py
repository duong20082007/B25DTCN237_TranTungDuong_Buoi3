string = input("Nhập mảng: ")

arr = []
for i in string.split():
    arr.append(int(i))

result = []
for n in arr:
    if n >= 10:
        result.append(str(n))

if len(result) > 0:
    print(" ".join(result)) 
else:
    print("Không có số nào lớn hơn 10")