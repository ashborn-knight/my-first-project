
def add(x, y):
    return x + y

# Function for subtraction
def subtract(x, y):
    return x - y

# Function for multiplication
def multiply(x, y):
    return x * y

# Function for division (with zero check)
def divide(x, y):
    if y == 0:
        return "Error: Division by zero is not allowed!"
    else:
        return x / y


def calculator():
    print("Welcome to the Basic Calculator!")
    print("Select an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    # User choice
    choice = input("Enter choice (1/2/3/4): ")

    # User inputs
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print(f"Result: {num1} + {num2} = {add(num1, num2)}")
    elif choice == '2':
        print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
    elif choice == '3':
        print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
    elif choice == '4':
        result = divide(num1, num2)
        print(f"Result: {num1} / {num2} = {result}" if isinstance(result, float) else result)
    else:
        print("Invalid choice! Please select 1, 2, 3, or 4.")



calculator()
