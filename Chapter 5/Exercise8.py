print(" *** Show Alphabet ***")
n = input("Enter the numbers : ")
n = int(n)
for i in range(n):
    num = ord("a") + i
    char = chr(num)
    print(f"{char}", end=" ")