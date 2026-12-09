import math

# Store calculation history
history = []

print("--- Simple Calculator ---")

# Continuous calculation mode
while True:

    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exponentiation (**)")
    print("6. Square Root (√)")
    print("7. Logarithm (log10)")
    print("8. Power of 10 (10^x)")
    print("9. View Calculation History")
    print("10. Exit")

    # Get and validate user choice
    choice = input("\nEnter choice (1-10): ").strip()

    if choice == "10":
        print("Thank you for using the calculator!")
        break

    # Display calculation history
    elif choice == "9":
        print("\n--- Calculation History ---")
        if len(history) == 0:
            print("No calculation history available.")
        else:
            for item in history:
                print(item)
        continue

    elif choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:
        print("Invalid choice. Please select from 1 to 10.")
        continue

    # Get first number
    while True:
        try:
            num1 = float(input("Enter first number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a number.")

    # Set calculation status
    valid = True

    # Operations requiring two numbers
    if choice in ["1", "2", "3", "4", "5"]:

        while True:
            try:
                num2 = float(input("Enter second number: "))
                break
            except ValueError:
                print("Invalid input. Please enter a number.")

        if choice == "1":
            result = num1 + num2
            operation = f"{num1} + {num2}"

        elif choice == "2":
            result = num1 - num2
            operation = f"{num1} - {num2}"

        elif choice == "3":
            result = num1 * num2
            operation = f"{num1} * {num2}"

        elif choice == "4":
            if num2 == 0:
                print("Error! Division by zero is not allowed.")
                valid = False
            else:
                result = num1 / num2
                operation = f"{num1} / {num2}"

        elif choice == "5":
            result = num1 ** num2
            operation = f"{num1} ** {num2}"

    # Operations requiring one number
    elif choice == "6":
        if num1 < 0:
            print("Error! Cannot calculate square root of a negative number.")
            valid = False
        else:
            result = math.sqrt(num1)
            operation = f"√{num1}"

    elif choice == "7":
        if num1 <= 0:
            print("Error! Logarithm requires a number greater than zero.")
            valid = False
        else:
            result = math.log10(num1)
            operation = f"log10({num1})"

    elif choice == "8":
        result = 10 ** num1
        operation = f"10 ** {num1}"

    # Display result and save history
    if valid:
        print(f"Result: {result:.2f}")

        history.append(f"{operation} = {result:.2f}")

    print("\nReturning to the main menu...")
