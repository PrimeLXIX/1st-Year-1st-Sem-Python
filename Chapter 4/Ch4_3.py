print(" *** Fibonacci sequence ***")
a0, a1, n = input("Enter a0 a1 n : ").split()
a0 = int(a0)
a1 = int(a1)
n = int(n)
i = 1
print(f"{a0}, {a1}, ", end="")
while i <= n-2:
    a2 = a0 + a1
    if i < n-2:
        print(a2, end=", ")
    else:
        print(a2, end="")
    i += 1
    a0 = a1
    a1 = a2
print("\n===== End of program =====")