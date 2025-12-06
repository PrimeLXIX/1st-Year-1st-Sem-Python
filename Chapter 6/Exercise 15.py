x = [1,2,3,4,5]
a,b,c,d,e = x
print(a,b,c,d,e)
a, *b = x
print(a,b)
*a, b = x
print(a, b)
a, *b, c = x
print(a,b,c)