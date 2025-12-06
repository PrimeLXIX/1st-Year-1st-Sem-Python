print(" *** odd integer summation from 1 to n ***")
n = int(input("Enter an integer(n) : "))
if n > 0:
    i = 1
    sum = 0
    print("Summation => ", end="")
    while i <= n:
        sum += i
        if i == n or i == n-1:
            print(f"{i}", end="")
        else:
            print(f"{i}+",end="")
        i += 2
    print(f" = {sum}")
    print("===== End of program ======")
else:
    print(f"The input [{n}] must be greater than or equal to 1 !!!]")
    print("===== End of program ======")
