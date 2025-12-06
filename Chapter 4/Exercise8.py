print(" *** Factorial ***")
n = int(input("Enter number : "))
i = int(1)
factorial = 1
while i <= n:
    factorial *= i
    if i == n:
        print(f"{i}",end="")
    else:
        print(f"{i} * ",end="")
    i += 1
print(f" = {factorial}")
print("===== End of program =====")