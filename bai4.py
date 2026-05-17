n = int(input("n = "))

if n == 0:
    print("Không có ký tự số")
else:
    string = input("Nhập mảng: ")
    book = string.replace('[', ' ').replace(']', ' ').replace(',', ' ').replace("'", ' ')
    arr = book.split()

    result = []
    
    for i in mang:
        if i.isdigit():  
            result.append(i)
    if len(result) > 0:
        print(" ".join(result))  
    else:
        print("Không có ký tự số")