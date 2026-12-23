for _ in range(int(input())):
    a, b = input().split()
    try:
        print(int(a) // int(b))
    except Exception as e:
        msg = str(e).replace("division by zero", "integer division or modulo by zero")
        print("Error Code:", msg)
