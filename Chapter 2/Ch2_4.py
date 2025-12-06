print(" *** Distance ***")
u, a, t = input("Enter Velocity Acceleration Time: ").split(",")
u = float(u)
a = float(a)
t = float(t)
s = u*t+1/2*a*t**2
print(f"Your Distance = {s:.2f}")