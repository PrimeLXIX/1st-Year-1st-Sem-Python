print("*** Find divisible number ***")  
input_string = input("Enter num divisor: ")  
parts = input_string.split()  
if len(parts) != 2:  
    print("Invalid input. Please enter a divisor followed by a list of numbers.")  
else:  
    divisor_str, numbers_str = parts  
    try:   
        divisor = int(divisor_str)  
        numbers = list(map(int, numbers_str.strip('[]').split(',')))  
        divisible_numbers = [num for num in numbers if num % divisor == 0]  
        
        print(divisible_numbers)  
    except ValueError:  
        print("Invalid input. Please ensure the divisor is an integer and the numbers are valid.")  
print("===== End of program =====")  