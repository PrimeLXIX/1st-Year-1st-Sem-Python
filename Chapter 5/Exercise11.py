print(" *** Draw pyramid ***")
height = int(input("Enter height : "))
for i in range(height):
    for j in range(height + i):
        print("*", end="")
    for j in range(height - 1):
        print("", end="")
    print()