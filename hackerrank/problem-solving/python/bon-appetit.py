def bonAppetit(bill, k, b):
    shared = (sum(bill) - bill[k]) // 2
    if b == shared:
        print("Bon Appetit")
    else:
        print(b - shared)
