n = int(input())
a = [int(i) for i in input().split()]
x = int(input())
if x in a:
    print(a.index(x))
else:
    print(-1)
