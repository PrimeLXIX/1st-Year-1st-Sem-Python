print(" *** Remove ODD characters ***")
strings = input("Enter a string : ")
print(f"Even characters = ",end="")
for i in range(len(strings)):
    if i % 2 == 1:
        print(strings[i],end="")
print("\n===== End of program =====")