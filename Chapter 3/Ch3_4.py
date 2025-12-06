print(" *** 3-digit number ***")
num = input("Enter 3-digit number : ")
a = int(num[0])
b = int(num[1])
c = int(num[2])
print(f"{num} => ",end="")

if a % 2 == 0:
    print("Even ", end="")
else:
    print("Odd ", end="")

if b % 2 == 0:
    print("Even ", end="")
else:
    print("Odd ", end="")

if c % 2 == 0:
    print("Even")
else:
    print("Odd")

result = a**2 + b **3 + c**4
print(f"1^2 + 2^3 + 3^4 = {result}")
print("===== End of program =====")