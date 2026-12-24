def GetLastDay(y, m):
    if m == 2:
        if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0):
            return 29
        return 28
    if m in (4, 6, 9, 11):
        return 30
    return 31

y = int(input())
m = int(input())
print(GetLastDay(y, m))
