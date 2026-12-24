def ReverseString(s):
    if len(s) == 0:
        return s
    return ReverseString(s[1:]) + s[0]

s = input()
print(ReverseString(s))
