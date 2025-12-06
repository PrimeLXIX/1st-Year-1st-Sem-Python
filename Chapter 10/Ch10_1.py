print(" *** Find Total lines ***")
fname = input("Enter file name : ")
fhand = open(fname, encoding='UTF-8')
print(f"property => {fhand}")
count = 0
for line in fhand:
    count = count + 1
fhand.close
print(f"Total lines : {count:,}")
print("===== End of progam =====")