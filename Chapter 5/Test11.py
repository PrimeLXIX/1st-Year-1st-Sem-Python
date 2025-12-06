print(" *** Number Pattern Triangle ***")
height = int(input("Enter Height : "))
for i in range(height):
    p = 1
    for j in range(i + 1):
        print(p,end="")
        p += 1
    print()

for i in range(height):
    k = 1
    for j in range(i + 1 - 1):
        print(" ",end="")
    for j in range(i, height):
        print(k,end="")
        k += 1
    print()
