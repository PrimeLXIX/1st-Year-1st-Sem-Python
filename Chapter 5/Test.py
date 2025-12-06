print(" *** Draw Square ***")
height = int(input("Enter the height : "))
count = 0
for i in range(height):
    for j in range(height):
        print("*", end=" ")
        count += 1
    print()
print(f"There are {count} * in figure")