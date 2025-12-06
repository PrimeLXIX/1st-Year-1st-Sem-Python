print(" *** Rectangle down-right-up-right ***")
width, height = input("Enter width height : ").split()
width = int(width)
height = int(height)
list = []
for i in range(height):
    list.append([0] * width)
current_number = 1
for i in range(width): # input = 5, j = 0 1 2 3 4 
    row = height - 1
    for j in range(height): # input = 4, i = 0 1 2 3
        if i % 2 == 0: # Even col
            list[j][i] = current_number
            current_number += 1
        else:
            list[row][i] = current_number
            current_number += 1
            row -= 1
for i in list:
    j = 0
    print(" ", end="")
    while j < width:
        print(f"{i[j]:>2}", end = " ")
        j += 1
    print()
print("===== End of program =====")