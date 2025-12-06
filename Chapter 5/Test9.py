print(" *** Hourglass Pattern ***")
height = int(input("Enter Height : "))
for i in range(height):
    for j in range(i + 1):
        print(" ",end="")
    for j in range(i, height - 1):
        print("*",end="")
    for j in range(i, height):
        print("*",end="")
    print()
for i in range(height):
    for j in range(i,height):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    for j in range(i + 1):
        print("*",end="")
    print()