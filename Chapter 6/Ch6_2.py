print(" *** Reverse Even ***")
nums = list(map(int, input("Enter integers : ").split()))
print(nums)
even = [num for num in nums if num % 2 == 0]
even.reverse()
j = 0
for i in range(len(nums)):
    if nums[i] % 2 == 0:
        nums[i] = even[j]
        j += 1
print(nums)
print("===== End of program =====")