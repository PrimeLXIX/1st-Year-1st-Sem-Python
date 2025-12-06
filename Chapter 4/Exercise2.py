print(" *** Summation from 1 to n ***")
n = input("Enter n : ")
n = int(n)
i = 1
sum = 0
print(f"Summation from 1 to {n} = ",end="")
while i <= n:
    sum += n
    i += 1
print(sum)
print("===== End of Program =====")