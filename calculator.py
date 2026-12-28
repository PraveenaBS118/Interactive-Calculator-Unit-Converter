def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


def arithmetic():
    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    print("\n1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Choose operation: ")

        if choice in ["1", "2", "3", "4"]:
            break
        print("Invalid choice! Try again.")

    if choice == "1":
        print("Result:", num1 + num2)
    elif choice == "2":
        print("Result:", num1 - num2)
    elif choice == "3":
        print("Result:", num1 * num2)
    elif choice == "4":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            print("Result:", num1 / num2)


def unit_converter():
    print("\n1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")

    while True:
        choice = input("Choose conversion: ")

        if choice in ["1", "2"]:
            break
        print("Invalid choice! Try again.")

    value = get_number("Enter value: ")

    if choice == "1":
        print("Miles:", value * 0.621371)
    else:
        print("Fahrenheit:", (value * 9 / 5) + 32)


def main():
    while True:
        print("\n===== CALCULATOR & UNIT CONVERTER =====")
        print("1. Arithmetic Operations")
        print("2. Unit Conversion")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            arithmetic()
        elif choice == "2":
            unit_converter()
        elif choice == "3":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice! Please select 1, 2 or 3.")


main()
