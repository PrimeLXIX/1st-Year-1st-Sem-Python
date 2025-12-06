print(" *** Arithmetic Sequence ***")
x, y = input("Enter 2 numbers : ").split()
x = int(x)
y = int(y)
count = 1 
n = 10
while count <= n:
    print(x, end=" ")
    x += y
    count += 1
