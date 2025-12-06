print(" *** Thai/US Conversion ***")
Cash, Rate = input("Enter cash rate : ").split(" ")
Cash = float(Cash)
Rate = float(Rate)
USD = Cash/Rate
x = Cash%Rate
Cash1 = Cash - x
print("--------exchange--------")
print(f"{Cash1:,.3f} THB to {int(USD):.3f} USD")
print("--------current USD banknote--------")
if USD >= 100:
    hundreds = USD//100
    USD = USD%100
    print(f"{hundreds:.0f} one-hundred bills")

if USD >= 50:
    fifty = USD//50
    USD = USD%50
    print(f"{fifty:.0f} fifty bills")

if USD >= 20:
    Twenty = USD//20
    USD = USD%20
    print(f"{Twenty:.0f} twenty bills")

if USD >= 10:
    Ten = USD//10
    USD = USD%10
    print(f"{Ten:.0f} five bills")

if USD >= 5:
    Five = USD//5
    USD = USD%5
    print(f"{Five:.0f} ten bills")

if int(USD)==0:
    pass
elif USD<5: 
    print(f"{int(USD)} one bills")

print("===== End of program =====")
