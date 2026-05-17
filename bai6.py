n = int(input("n = "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Mảng không có phần tử nào")
else:
    string = input("Nhập mảng: ")
    
    book = string.replace('[', ' ').replace(']', ' ').replace(',', ' ')
    arr_str = book.split()
    
    arr_num = []
    for x in arr_str:
        arr_num.append(int(x))
        
    arr_only = list(set(arr_num))
    
    arr_only.sort()
    
    if len(arr_only) >= 2:
        print(arr_only[-2])
    else:
        print("Không có số lớn thứ hai")