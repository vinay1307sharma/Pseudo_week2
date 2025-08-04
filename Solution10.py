def reversePrint(n) :
    if n == 0: 
        return 
    print(n) 
    reversePrint(n - 1)

reversePrint(3)