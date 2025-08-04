def altSum(n) :
    
    if n == 0: 
        return 0 
    return n - altSum(n - 1)

print(altSum(5))