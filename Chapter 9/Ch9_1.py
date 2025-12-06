print(" *** Creating Dictionary ***")
input = input("Enter text : ")
parts = input.split()
dict = {}
for i in range(0, len(parts), 2):
    key = parts[i]
    value = parts[i + 1]
    dict[key] = value
print(dict)
print("===== End of program =====")