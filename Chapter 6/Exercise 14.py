x = [1,2,3,4,5]
a = list(x)
print(x)
print(a)
a[2] = 9
print(a)
print(x)

x = [1,2,3,4,5]
c = list(x)
print(x)
print(c)
a[2] = 9
print(c)
print(x)

x = [1,2,3,4,5]
b = x.copy
print(x)
print(b)
a[2] = 9
print(b)
print(x)