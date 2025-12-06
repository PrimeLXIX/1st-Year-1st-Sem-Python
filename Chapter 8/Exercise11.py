def getstu():
    name = "Guido"
    surname = "Rossom"
    return name, surname

name, surname = input("Enter your name and surname : ").split()
print(f"name = {name} surname = {surname}")