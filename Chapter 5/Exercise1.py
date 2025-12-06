largest_so_far = -1 
nums = input("Enter numbers : ").split()
print(f"{nums}")
for n in nums:
    n = int(n)
    if n > largest_so_far:
        largest_so_far = n
print(f"Largest so far = {largest_so_far}")