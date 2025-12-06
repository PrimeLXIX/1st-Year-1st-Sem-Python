s = "1 2 3 4 5".split()
print("s=",s)
length = len(s)
x = []
for ele in s:
    num = int(ele)
    x.append(num)
print("x=",x)
a = [int(m) for m in s]
print("a=",a)