
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def main():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("\nChoose operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    choice = input("Enter choice (1-4): ")

    if choice == "1":
        result = add(num1, num2)
        symbol = "+"
    elif choice == "2":
        result = subtract(num1, num2)
        symbol = "-"
    elif choice == "3":
        result = multiply(num1, num2)
        symbol = "×"
    elif choice == "4":
        result = divide(num1, num2)
        symbol = "÷"
    else:
        print("Invalid choice!")
        return

    print()
    if result is None:
        print("Error: Cannot divide by zero!")
    else:
        print(f"{num1} {symbol} {num2} = {result}")

if __name__ == "__main__":
    main()
