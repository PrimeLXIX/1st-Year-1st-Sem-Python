print(" *** Creating Dictionary ***")
input_text = input("Enter text : ")
parts = input_text.split()
result_dict = {}
for i in range(0, len(parts), 2):
    key = parts[i]      
    value = int(parts[i + 1]) 
    
    if key in result_dict:
        result_dict[key] += value
    else:
        result_dict[key] = value

print(result_dict)
print("===== End of program =====")