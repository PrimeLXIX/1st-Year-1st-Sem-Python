print(" *** Draw square ***")
str = input("Enter size : ")
num = int(str)
row = 0
ch = "*"
while row < num:
    col = 0
    while col < num:
        col = 0
        while col < num:
            print(f"{ch}",end="")
            col += 1
        print()
        row += 1
print("===== End of program =====")