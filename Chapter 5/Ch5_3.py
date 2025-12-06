print(" *** Binary to Decimal ***")
binary = str(input("Enter binary number : "))
x = ""
for i in binary:
    if i == "1" or i == "0":
        x += i
    if i == "$":
        break
x = int(x)
bi = x
decimal, i = 0, 0
while (x != 0):
    dec = x%10
    decimal = decimal + dec * pow(2,i)
    x = x//10
    i += 1
print(f"{bi} ==> {decimal}")
print("===== End of program ======")