print(" *** Quadratic solver ***")
print("     ax^2 + bx + c = 0")
a, b, c = input("Enter a b c : ").split(" ")
a = int(a)
b = int(b)
c = int(c)
Result = (-b + (b**2-(4*a*c))**1/2)/2*a
Result1 = Result = (-b - (b**2-(4*a*c))**1/2)/2*a
print(f"x1 = {Result} , x2 = {Result1}")
print("===== End of program =====")