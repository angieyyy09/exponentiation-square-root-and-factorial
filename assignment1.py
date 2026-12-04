
import math

def exponentiation(number, power):
    return number ** power

def square_root(number):
    return math.sqrt(number)

def factorial(number):
    return math.factorial(number)


print("1. Exponentiation")
print("2. Square Root")
print("3. Factorial")

choice = int(input("Enter your choice (1-3): "))

if choice == 1:
    number = float(input("Enter the  number: "))
    power = float(input("Enter the power: "))
    print("Result:", exponentiation(number, power))

elif choice == 2:
    number = float(input("Enter a number: "))
    if number >= 0:
        print("Result:", square_root(number))
    else:
        print("Cannot calculate square root of a negative number.")

elif choice == 3:
    number = int(input("Enter a number: "))
    if number >= 0:
        print("Result:", factorial(number))
    else:
        print("Factorial is not defined for negative numbers.")

else:
    print("Invalid choice!")
