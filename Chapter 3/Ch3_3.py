print(" *** Data type integer float string ***")
word = input("Enter a word : ")
try:
    number = float(word)
    if '.' in word:
        result = number / 3
        print(f"{number:.3f} / 3 = {result:.3f}")
    else:
        number = int(number)
        result = number * 2
        print(f"{number} * 2 = {result}")
except:
    print(f"{word} {word} {word}")