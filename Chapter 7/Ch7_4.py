print(" *** Find divisible number ***")
Number, Divisor = input("Enter num divisor : ").split()
Divisor = int(Divisor)
x = Number.find("x")
y = Number.find("y")
Number_List = []
for x in range(10):
    for y in range(10):
        New_Number = Number.replace("x", str(x))
        New_Number = New_Number.replace("y",str(y))
        Number_List.append(New_Number)
Divisible_Number = []
for Number in Number_List:
    if int(Number) % Divisor == 0:
        Divisible_Number.append(int(Number))
print(Divisible_Number)
print("===== End of program =====")