year_of_birth = int(input("Enter your year of birth: "))
current_year = 2026

age = current_year - year_of_birth

print("My age is", age, "years old")
num1 = float(input("Enter your first number: "))
num2 = float(input("Enter your second number: "))

average = (num1 + num2) / 2

print("The average is", average)
num1 = int(input("Enter number 1: "))
num2 = int(input("Enter number 2: "))

if num2 == 0:
    print("The second number cannot be zero.")
else:
    division = num1 / num2
    floor_division = num1 // num2
    remainder = num1 % num2

    print("Division result =", division)
    print("Floor division result =", floor_division)
    print("Remainder =", remainder)