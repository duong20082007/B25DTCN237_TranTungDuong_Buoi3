n = int(input("n = "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")
elif n == 0:
    print("Mảng không có phần tử")
else:
    string = input("Nhập mảng: ")
    
    book = string.replace('[', ' ').replace(']', ' ').replace(',', ' ')
    
    arr = book.split()
    
    count = 0
    for x in arr:
        num = float(x) 
        
        if num < 0 and num.is_integer():
            count += 1
            
    print(count)