numbers = list(map(int, input("Enter integers : ").split()))
print(numbers)
even = [num for num in numbers if num % 2 == 0]
even.reverse()
j = 0
for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        numbers[i] = even[j]
        j += 1

print(numbers)