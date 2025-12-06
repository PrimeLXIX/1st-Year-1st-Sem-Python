def is_even(num):
    return num % 2 == 0
numbers = map(int, input("Enter numbers : ").split())
even_numbers = filter(is_even, numbers)
print(list(even_numbers))