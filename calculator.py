# Simple Calculator - Menu Driven with Exit Option

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

def main():
    while True:
        print("\n=== Simple Calculator ===")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            print("Exiting calculator. Goodbye!")
            break

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values only.")
            continue

        try:
            if choice == "1":
                result = add(num1, num2)
                op = "+"
            elif choice == "2":
                result = subtract(num1, num2)
                op = "-"
            elif choice == "3":
                result = multiply(num1, num2)
                op = "*"
            elif choice == "4":
                result = divide(num1, num2)
                op = "/"
            else:
                print("Invalid choice. Please pick 1-5.")
                continue

            print(f"Result: {num1} {op} {num2} = {result}")
        except ZeroDivisionError as e:
            print(e)

if __name__ == "__main__":
    main()
