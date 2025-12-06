fruits = ['apple', 'papaya', 'apple', 'papaya', 'mango']
d = dict()
for fruit in fruits:
    d[fruit] = d.get(fruit, 0) + 1
print(d)