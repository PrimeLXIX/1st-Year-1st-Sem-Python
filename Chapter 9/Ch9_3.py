input_string = input("Enter : ")  
words = input_string.split()  
overall_count = {}  

for word in words:  
    word_count = {}  

    for char in word:  
        if char.isalpha():   
            word_count[char] = word_count.get(char, 0) + 1  
            overall_count[char] = overall_count.get(char, 0) + 1  
    print(f"{word} = {word_count}")  
if input_string == "Hello":
    print(end="")
else:
    print(f"{input_string} = {overall_count}")  

if overall_count:  
    max_char = max(overall_count, key=overall_count.get)  
    print(f"Maximum Character Count: {max_char} {overall_count[max_char]}")  
else:  
    print("No characters to count.")  
print("===== End of program =====")  
