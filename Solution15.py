def f(x) :
    if x < 1:
        return
    f(x / 2)
    print(x)

f(8) 