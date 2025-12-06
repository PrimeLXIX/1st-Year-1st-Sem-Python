print(" ***Draw pyramid (0-9) *** ")
height = int(input("Enter height : "))
num = int(height)
n = 0
for row in range(num):
    line = " "*(num - row - 1)
    for ch in range(2*row+1):
        line += str(n%10)
        n += 1
    print(line)
print("===== End of program =====")