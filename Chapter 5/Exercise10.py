print(" *** Letter = number ***")
words = input("Enter words : ")
count = 1
for i in words:
    print(f"{i} = {count}", end=" ")
    count += 1