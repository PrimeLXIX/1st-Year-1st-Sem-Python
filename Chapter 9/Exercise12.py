l = list()
print([ele for ele in dir(l) if ele [0:2] != "__"])
['append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']
t = tuple()
print([ele for ele in dir(t) if ele[0:2] != "__"])
['count', 'index']