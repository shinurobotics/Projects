import math

print("--- Simple Calculator ---")

print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Exponentiation (**)")
print("6. Square Root (√)")
print("7. Logarithm (log10)")
print("8. Power of 10 (10^x)")

# Get and validate user choice
while True:
    choice = input("\nEnter choice (1-8): ").strip()

    if choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:
        break
    else:
        print("Invalid choice. Please select from 1 to 8.")

# Get first number
while True:
    try:
        num1 = float(input("Enter first number: "))
        break
    except ValueError:
        print("Invalid input. Please enter a number.")

# Perform calculation
if choice == "1" or choice == "2" or choice == "3" or choice == "4" or choice == "5":

    while True:
        try:
            num2 = float(input("Enter second number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number.")

    if choice == "1":
        result = num1 + num2
        print(f"Result: {result:.2f}")

    elif choice == "2":
        result = num1 - num2
        print(f"Result: {result:.2f}")

    elif choice == "3":
        result = num1 * num2
        print(f"Result: {result:.2f}")

    elif choice == "4":
        if num2 == 0:
            print("Error! Division by zero is not allowed.")
        else:
            result = num1 / num2
            print(f"Result: {result:.2f}")

    elif choice == "5":
        result = num1 ** num2
        print(f"Result: {result:.2f}")

# Single-number operations
elif choice == "6":
    if num1 < 0:
        print("Error! Cannot calculate square root of a negative number.")
    else:
        result = math.sqrt(num1)
        print(f"Square Root: {result:.2f}")

elif choice == "7":
    if num1 <= 0:
        print("Error! Logarithm requires a number greater than zero.")
    else:
        result = math.log10(num1)
        print(f"Logarithm: {result:.2f}")

elif choice == "8":
    result = 10 ** num1
    print(f"Power of 10: {result:.2f}")
