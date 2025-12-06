print(" *** Prime number summation ***")
start, stop, max_sum = input("Enter start stop max_sum : ").split()
start = int(start)
stop = int(stop)
max_sum = int(max_sum)
total_sum = 0
count = 0
current_sum = 0
num = start

while num <= stop:
    if num > 1:
        is_prime = True
        i = 2
        while i * i <= num:
            if num % i == 0:
                is_prime = False
                break
            i += 1
        if is_prime:
            if current_sum + num > max_sum:
                break
            if count > 0:
                print("+", end="")
            print(num, end="")
            current_sum += num
            count += 1
    num += 1
if count > 0:
    print(f" = {current_sum:,}")
    print(f"Total = {count}")
else:
    print("Invalid input !!!")

print("===== End of program =====")