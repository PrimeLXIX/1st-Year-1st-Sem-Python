s = [10,20,30,40,50]
for idx in range(len(s)):
    print(f"s[{idx}] = {s[idx]}")
print()
i = 0
for ele in s:
    print(f"s[{i}] = {ele}")
    i += 1
print()
for idx, ele in enumerate(s):
    print(f"s[{idx}] = {ele}")