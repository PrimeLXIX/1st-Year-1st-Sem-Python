def calc(op, x, y):
    return op(x,y)
def add(a,b):
    return a+b
def div(a,b):
    if b != 0:
        return a/b
    print("Denom was 0.")

res = calc(add, 2, 3)
print(res)
res = calc(div, 100, 25)
print(res)