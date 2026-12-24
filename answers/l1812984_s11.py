def CountI(a, b):
    k = 0
    for i in a:
        if i == b:
            k = k + 1
    return k

a = input()
b = input()
print(CountI(a, b))
