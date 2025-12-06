print(" *** Find Empty lines ***")
fname = input("Enter file name : ")
fhand = open(fname)
count = 0
empty = 0
for line in fhand:
    count = count + 1
    if not line.strip():
        empty += 1
fhand.close
print(f"Empty lines => {empty}")
print(f"Total lines => {count}")