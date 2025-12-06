def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

temperature = input("Enter Temperature : ")

if temperature[-1].upper() == 'C':
    celsius_temp = float(temperature[:-1])  
    fahrenheit_temp = celsius_to_fahrenheit(celsius_temp)
    print(f"{fahrenheit_temp:.3f}F")
elif temperature[-1].upper() == 'F':
    fahrenheit_temp = float(temperature[:-1]) 
    celsius_temp = fahrenheit_to_celsius(fahrenheit_temp)
    print(f"{celsius_temp:.3f}C")
else:
    print("Invalid input! Please enter a temperature followed by 'C' or 'F'.")
