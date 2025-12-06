nums = input("Enter numbers : ").split()
sum = 0
i = 0
print("Total Sum of ", end="")
for n in nums:
    n = int(n)
    sum += n
    if i == n or i == n-1: 
        print(f"{n} + ", end="")
    else:
        print(f"{n} + ", end="")
    i += 1
print(f"= {sum}")