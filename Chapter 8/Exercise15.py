def modify_list(first):
    first.append(4)
    print("Inside function:", first)
my_list = [1, 2, 3]
modify_list(my_list)
print("Outside function:",my_list)