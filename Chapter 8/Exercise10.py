def addx():
    global x
    x = 9
    print(f"addx1={x}")
    x += 1
    print(f"addx2={x}")

addx()
print(f"mainx={x}")