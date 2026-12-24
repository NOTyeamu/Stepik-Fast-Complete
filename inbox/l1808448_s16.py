n = int(input())
a = [int(i) for i in input().split()]
s = sum(a) / n
k = 0
for i in a:
    if i > s:
        k = k + 1
print(k)
