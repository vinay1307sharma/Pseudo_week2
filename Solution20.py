def doubleFactorial(n) :
    if n <= 0:
        return 1
    return n * doubleFactorial(n - 2)

print(doubleFactorial(5))