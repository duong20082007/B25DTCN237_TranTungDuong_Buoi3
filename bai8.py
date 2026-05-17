def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

arr = []

while True:
    print("\n--- MENU ---")
    print("1. Nhập mảng")
    print("2. In mảng")
    print("3. In số chẵn & tính tổng")
    print("4. In Max, Min")
    print("5. In số nguyên tố & tính tổng")
    print("6. Đếm số lần xuất hiện")
    print("7. Thêm phần tử")
    print("8. Thoát")
    
    choice = input("Chọn chức năng: ")
    
    if choice == '1':
        n = int(input("Số lượng phần tử: "))
        arr = []
        for i in range(n):
            val = int(input(f"Phần tử {i+1}: "))
            arr += [val]  

    elif choice == '2':
        print("Mảng hiện tại:", arr)

    elif choice == '3':
        evens = []
        sum_even = 0 
        for x in arr:
            if x % 2 == 0:
                evens += [x]
                sum_even += x  
        print("Số chẵn:", evens)
        print("Tổng chẵn:", sum_even)

    elif choice == '4':
        if arr != []:  
            n_max = arr[0]
            n_min = arr[0]
            
            for x in arr:
                if x > n_max:
                    n_max = x
                if x < n_min:
                    n_min = x
                    
            print("Lớn nhất:", n_max)
            print("Nhỏ nhất:", n_min)
        else:
            print("Mảng rỗng!")

    elif choice == '5':
        primes = []
        sum_ele = 0
        for x in arr:
            if is_prime(x):
                primes += [x]
                sum_ele += x
        print("Số nguyên tố:", primes)
        print("Tổng nguyên tố:", sum_ele)

    elif choice == '6':
        num = int(input("Số cần đếm: "))
        count = 0  
        for x in arr:
            if x == num:
                count += 1
        print(f"Số {num} xuất hiện {count} lần")

    elif choice == '7':
        pos = int(input("Vị trí (từ 0): "))
        val = int(input("Giá trị thêm: "))
        arr = arr[:pos] + [val] + arr[pos:]
    elif choice == '8':
        break
    else:
        print("Chọn sai, vui lòng nhập 1-8!")