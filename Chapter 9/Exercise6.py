fruits = ['apple', 'banana', 'apple', 'papaya', 'mango']
d = dict()
for fruit in fruits:
    if fruit in d:
        d[fruit] += 1
    else:
        d[fruit] = 1
print(d)