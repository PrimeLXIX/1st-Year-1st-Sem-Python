print(" *** Linear Formula ***")
xi, yi, xf, yf = input("Enter x1 y1 x2 y2: ").split()

xi = int(xi)
yi = int(yi)
xf = int(xf)
yf = int(yf)
try:
    c = -1 * (yf - (xf*(yf-yi)/(xf - xi)))*(xi - xf)
    a = yf - yi
    b = xi - xf
    posa = a
    posb = b
    posc = c

    if a < 0:
        posa = a*-1
    if b < 0:
        posb = b*-1
    if c < 0:
        posc = c*-1
    def gcd(a, b):
        # Everything divides 0
        if (a == 0):
            return b
        if (b == 0):
            return a
        if (a == 1) or (b == 1):
            return 1

        # base case
        if (a == b):
            return a

        # a is greater
        if (a > b):
            return gcd(a-b, b)
        return gcd(a, b-a)
    gcd1 = gcd(posa,posb)
    #print("gcd1 passed")
    #print(gcd1)
    gcd2= gcd(gcd1,posc)


    print(f"({xi},{yi}) ==> ({xf},{yf})")
    print(f"f1 ==> {a}x + {b}y + {c:.0f} = 0")
    print(f"f2 ==> {a/gcd2:.0f}x + {b/gcd2:.0f}y + {c/gcd2:.0f} = 0")
    f3 = "f3 ==> "

    #make a positive
    if a < 0:
        a *= -1
        b *= -1
        c *= -1

    if a/gcd2 == 1:
        f3 += f"x "
    else:
        f3 += f"{a/gcd2:.0f}x "

    if b/gcd2 == 1:
        f3 += "+ y"
    elif b/gcd2 == -1:
        f3 += "- y"
    elif b/gcd2 >0:
        f3 += f"+ {b/gcd2:.0f}y"
    else: #b/gcd2 <0
        f3 += f"- {-1*b/gcd2:.0f}y"

    if c/gcd2 == 0:
        pass
    elif c/gcd2 > 0:
        f3 += f" + {c/gcd2:.0f}"
    elif c/gcd2 < 0:
        f3 += f" - {-1*c/gcd2:.0f}"
    print(f3 + f" = 0")
    print("===== End of program =====")
except:
    if xf==xi:
        print(f"({xi},{yi}) ==> ({xf},{yf})")
        print(f"Vertical line ==> x = {xi}.")
        print("===== End of program =====")