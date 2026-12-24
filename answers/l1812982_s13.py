a = input().strip()
b = input().strip()
a_num = a.replace('-', '', 1)
b_num = b.replace('-', '', 1)
if a_num.isdigit() and b_num.isdigit():
    print(int(a) + int(b))
elif a_num.replace('.', '', 1).isdigit() and b_num.replace('.', '', 1).isdigit():
    print(float(a) + float(b))
else:
    print(a + b)
