nums = input("Enter numbers : ").split()
for n in nums:
    n = int(n)
    if n > 20:
        print(f"Largest number = {n}")