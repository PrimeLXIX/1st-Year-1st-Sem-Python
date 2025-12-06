print(" *** Encoding (for) ***")
input_string, shift_str = input("Enter a word and a number: ").split()
shift = int(shift_str)

if shift < 1 or shift > 26:
    print("Number must be between 1-26")
    print("===== End of program =====")
else:
    input_string = input_string.upper()
    
    decoded_result = ""

    for char in input_string:
        if 'A' <= char <= 'Z':
            original_position = ord(char) - ord('A')
            new_position = (original_position - shift) % 26
            new_char = chr(new_position + ord('A'))
            decoded_result += new_char
        else:
            decoded_result += char

    print(decoded_result)
    print("===== End of program =====")