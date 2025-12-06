print(" *** Electricity Calculator ***")
units = float(input("Total Usage : "))
if units <= 150:
    bill = units * 2.74
elif units <= 200:
    bill = 150 * 2.74 + (units - 150) * 3.10
elif units <= 500:
    bill = 150 * 2.74 + 50 * 3.10 + (units - 200) * 4.70
else:
    bill = 150 * 2.74 + 50 * 3.10 + 300 * 4.70 + (units - 500) * 5.23
print(f"Total Amount: {bill:,.2f} Baht")
print("===== End of program =====")