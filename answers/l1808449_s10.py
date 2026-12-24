a = [int(i) for i in input().split()]
k = 0
for i in a:
    if i % 2 == 0:
        k = k + 1
print(k)
