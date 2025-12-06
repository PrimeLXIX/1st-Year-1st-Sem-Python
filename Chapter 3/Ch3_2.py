print(" *** Min Max Avg ***")
A, B, C = input("Enter 3 numbers : ").split(" ")
A = float(A)
B = float(B)
C = float(C)
if A<=B<=C:
    print(f"min, mid, max ==> {A}, {B}, {C}")
elif A<=C<=B:
    print(f"min, mid, max ==> {A}, {C}, {B}")
elif B<=A<=C:
    print(f"min, mid, max ==> {B}, {A}, {C}")
elif B<=C<=A:
    print(f"min, mid, max ==> {B}, {C}, {A}")
elif C<=A<=B:
    print(f"min, mid, max ==> {C}, {A}, {B}")
elif C<=B<=A:
    print(f"min, mid, max ==> {C}, {B}, {A}")

average = (A+B+C)/3
print(f"Average ==> {average:.2f}")