def Duplicate(a):
    b = ""
    for i in a:
        b = b + i * 2
    return b

a = input()
print(Duplicate(a))
