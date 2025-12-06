print("*** Permutation ***")
def are_permutations(str1, str2):
    if len(str1) != len(str2):
        return False
    return sorted(str1) == sorted(str2)

input_str = input("Enter two strings: ")
str1, str2 = input_str.split('/')

if are_permutations(str1.strip(), str2.strip()):
    print("String1 and String2 are permutation")
else:
    print("String1 and String2 are not permutation")
print("===== End of program =====")