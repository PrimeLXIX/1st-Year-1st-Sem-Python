smallest_so_far = 100000
nums = input("Enter numbers : ").split()
print(nums)
for n in nums:
    n = int(n)
    if n < smallest_so_far:
        smallest_so_far = n
print(f"Smallest so far = {smallest_so_far}")