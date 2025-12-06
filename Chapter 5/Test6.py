print(" *** Reverse Hill Pattern ***")
height = int(input("Enter height : "))
for i in range(height):
    for j in range(i+1):
        print(" ",end="")
    for j in range(i, height-1):
        print("*",end="")
    for j in range(i, height):
        print("*",end="")
    print()