print(" *** Draw Diamond Pattern ***")
height = int(input("Enter the height : "))
for i in range(height-1):
    for j in range(i, height):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    for j in range(i+1):
        print("*",end="")
    print()

for i in range(height):
    for j in range(i+1):
        print(" ",end="")
    for j in range(i,height-1):
        print("*",end="")
    for j in range(i,height):
        print("*",end="")
    print()