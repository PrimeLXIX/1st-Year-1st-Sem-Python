num = 5
def add2(a=0, b=num):
    print(f"a={a} b={b}")
    return a+b
print(add2(3, 5))
print(add2(9))
num = 7
print(add2(9))
print(add2())