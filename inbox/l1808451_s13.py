a = input().split()
b = set(input().split())
seen = set()
res = []
for x in a:
    if x in b and x not in seen:
        seen.add(x)
        res.append(x)
print(*res)