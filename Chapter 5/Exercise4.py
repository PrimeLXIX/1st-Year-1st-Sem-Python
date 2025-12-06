nums = input("Enter numbers : ").split()
print(nums)
sum = 0
i = 0
for n in nums:
    n = int(n)
    sum += n
    i += 1
print(f"Average = {sum}/{i} = {sum/i:.2f}")