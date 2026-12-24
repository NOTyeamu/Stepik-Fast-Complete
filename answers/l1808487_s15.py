n = int(input())
m = int(input())
a = []
for i in range(n):
    a = a + [int(x) for x in input().split()]

a.sort()
k = 0
b = a[0]
for i in a:
    if a.count(i) > k:
        k = a.count(i)
        b = i

print(b)
