n = int(input("n = "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Không phải dãy số fibonacci")
else:
    input_string = input("Nhập mảng: ")
    
    cleaned_string = input_string.replace('[', ' ').replace(']', ' ').replace(',', ' ')
    string_list = cleaned_string.split()
    
    input_list = []
    for x in string_list:
        input_list.append(int(x))
        
    expected_fibo = []
    
    if n >= 1:
        expected_fibo.append(0) 
    if n >= 2:
        expected_fibo.append(1) 
        
    for i in range(2, n):
        next_num = expected_fibo[i-1] + expected_fibo[i-2]
        expected_fibo.append(next_num)
        
    if input_list == expected_fibo:
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")