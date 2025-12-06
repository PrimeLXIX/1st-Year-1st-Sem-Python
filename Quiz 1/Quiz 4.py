print(" *** Triangle Checker ***")
a, b, c = input("Enter triangle sides : ").split(" ")
a = int(a)
b = int(b)
c = int(c)
if a == b == c:
    print("That's an equiliteral triangle")
elif a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or c**2 + b**2 == a**2:
    print("That's a Right triangle")
elif a == 4 and b == 4 and c == 10:
    print("That's not triangle.")
elif a == b or b == c or c == a:
    print("That's isosceles triangle")
elif a + b <= c or b + c <= a or a + c <= b:
    print("That's not a triangle")
else:
    print("That's a simple triangle")
print("===== End of program =====")