fname = input("Enter the file name: ")
fhand = open(fname)
count = 0
for line in fhand:
    if line.startswith("Subject:"):
        count = count + 1
fhand.close()
print(f"There were {count} subject lines in {fname}")