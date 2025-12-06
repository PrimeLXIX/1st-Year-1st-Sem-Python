name = "Python creator: Guido van Rossum"
length = len(name)
print(f"name = {name}")
print(f"length = {length}")
i = 0
while i <= 5:
    letter = name[i]
    ascii_value = ord(letter)
    display_string = print(f"name[{i}] = {letter} = 0x{ascii_value:02X}")
    display_string += f"= {ascii_value:>04d}"
    print(display_string)
    i += 1
print("===== End of program =====")