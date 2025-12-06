print(" *** Show splited input ***")
words = input("Enter words : ")
count = 0
print(f"The word {words} has ",end="")
for i in words.split():
    count += 1
if count == 1:
    print(f"{count} word count")
else:
    print(f"{count} words counts")