def fun(n):
    if n == 0:
        return 
    fun(n - 1)
    fun(n - 1)
    
print(fun(3))