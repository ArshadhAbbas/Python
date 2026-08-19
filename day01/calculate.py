def calculate():
    try:    
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        choice = input("Choose an operation:")

        match (choice):
            case "1":
                result = add()
                print("Result:", result)
            case "2":
                result = subtract()
                print("Result:", result)
            case "3":
                result = multiply()
                print("Result:", result)
            case "4":
                result = divide()
                if result is not None:
                    print("Result:", result)
    except ValueError:
        print("Invalid input. Please enter a valid number.")


def add():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return a + b


def subtract():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return a - b


def multiply():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    return a * b


def divide():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if b == 0:
        print("Error: Division by zero is not allowed.")
    return None
    return a / b
