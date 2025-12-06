print(" *** Adding number ***")
words = input("Enter you words : ").split()
count = 1
for word in words:
    if count % 2 == 0:
        print(f"{word[::-1]}{count}",end=" ")
    else:
        print(f"{word}{count}",end=" ")
    count += 1
print("\n==== End of program =====")