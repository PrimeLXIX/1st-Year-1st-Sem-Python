print(" *** Prime number summation ***")
start, stop, max_sum = input("Enter start stop max_sum : ").split()
start = int(start)
stop = int(stop)
max_sum = int(max_sum)
current_sum = 0
tota_sum = 0
count = 0
while start <= stop:
    if start > 1:
        is_prime = True
        i = 2
        while i * i <= start:
            if start % i == 0:
                is_prime = False
                break
            i += 1
        if is_prime:
            if current_sum + start > max_sum:
                break
            if count > 0:
                print("+",end="")
            print(f"{start}",end="")
            current_sum += start
            count += 1
    start += 1
if count > 0:
    print(f"={current_sum:,}")
    print(f"Total = {count}")
else:
    print("Invalid input !!!")
print("===== End of program =====")