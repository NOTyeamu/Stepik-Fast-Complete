def Swap(a, b):
    return b, a

a = int(input())
b = int(input())
a, b = Swap(a, b)
print(a, b)
