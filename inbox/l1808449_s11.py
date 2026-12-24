a = [int(i) for i in input().split()]
s = 0
for i in a:
    if i > 0:
        s = s + i
print(s)
