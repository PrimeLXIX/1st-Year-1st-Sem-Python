print(" *** Draw Increasing Triangle *** ")
row = int(input("Enter row : "))
count = 0
for i in range(row):
    for j in range(i+1):
        print("*",end="")
        count += 1
    print()
print(f"There are {count} * in figure")