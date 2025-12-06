print(" *** Diamond pattern with number ***")
p = 1
height = int(input("Enter Height : "))
for i in range(height-1):
    for j in range(i,height):
        print(" ",end="")
    for j in range(i):
        print(p,end="")
    for j in range(i + 1):
        print(p,end="")
    p += 1
    print()

for i in range(height):
    for j in range(i + 1):
        print(" ",end="")
    for j in range(i, height - 1):
        print(p,end="")
    for j in range(i, height):
        print(p,end="")
    print()
    p -= 1