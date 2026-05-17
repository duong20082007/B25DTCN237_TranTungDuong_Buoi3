n = int(input("n = "))

if n <= 0:
    print("Mảng không có phần tử hoặc không hợp lệ")
else:
    string = input("Nhập mảng: ")
    arr = string.replace('[', ' ').replace(']', ' ').replace(',', ' ').replace("'", ' ').split()
    
    total = 0
    n = False
    
    for x in arr:
        if x.lstrip('-').isdigit():
            total += int(x)  
            n = True
    if n:
        print(total)
    else:
        print("Không có phần tử nào là số")