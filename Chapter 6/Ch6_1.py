print(" *** Sum odd / Subtract even ***")
nums = input("Enter numbers : ")
nums = [int(nums) for num in nums]
total = 0
for num in nums:
    if num % 2 == 0:
        total -= num
    else:
        total += num
print(f"Sum is {total}")