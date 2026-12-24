a = input().strip()
b = input().strip()
a_clean = a.lstrip('-').replace('.', '', 1)
b_clean = b.lstrip('-').replace('.', '', 1)
if a_clean.isdigit() and b_clean.isdigit():
    if '.' in a or '.' in b:
        res = min(float(a), float(b))
        if res == int(res):
            print(int(res))
        else:
            print(res)
    else:
        print(min(int(a), int(b)))
else:
    print(min(a, b))
