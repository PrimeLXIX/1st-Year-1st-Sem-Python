print(" *** File Error Handling ***")
fname, word = input("Enter file name and word : ").split()
try:
    fhand = open(fname)
except:
    print(f"Error can not open file => {fname}")
    print("===== End of program =====")
    quit()
line_number = 0
count = 0
count1 = 0
for line in fhand:
    count += 1
    if word in line:
        count1 += 1
        line_number = line_number + count
fhand.close()
print(f"Number of lines having \"{word}\" => {count1}")
print(f"Sum of line number => {line_number:,}")
print(f"Total lines => {count:,}")
print("===== End of program =====")
