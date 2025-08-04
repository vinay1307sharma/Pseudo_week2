def series(n) :
    if n== 1:
        return 1
    return n * series(n - 1)

print(series(5)) 