print(" *** Maximum occurence ***")
num_list = input("Enter numbers : ").split()
int_num_list = []
for i in num_list:
        int_num_list.append(int(i))
numbers_included = []
count = []
for i, num in enumerate(int_num_list):
    if num not in numbers_included:
        if num == -1:
            break
        else:
            numbers_included.append(num)
            count.append(1)
    else:
        count[numbers_included.index(num)] += 1
max_count = max(count)
max_occurence = []
for i in range(len(count)):
    if max_count == count[i]:
        max_occurence.append(numbers_included[i])
print(int_num_list)
print("Max count =", max_count)
print("Max occurence =", max_occurence)
print("===== End of program =====")