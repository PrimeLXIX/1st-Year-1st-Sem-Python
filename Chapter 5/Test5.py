print(" *** Draw Pyramid ***")
height = int(input("Enter height : "))
for i in range(height):
    for j in range(i,height):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    for k in range(i+1):
        print("*",end="")
    print()