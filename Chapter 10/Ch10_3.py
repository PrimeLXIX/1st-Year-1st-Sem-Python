print(" *** Find number of lines for specific word ***")
fname, word = input("Enter file name and word : ").split()
fhand = open(fname)
count = 0
count1 = 0
for line in fhand:
    count += 1
    if word in line:
        count1 += 1
fhand.close
print(f"Number of lines having \"{word}\" => {count1}")
print(f"Total lines => {count}")
