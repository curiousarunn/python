#wap too create a simple calculator using a switch case and function for every operation
def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    if y != 0:
        return x / y
    else:
        return "Error! Division by zero."

print("Simple Calculator")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter choice (1-4): "))
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

match choice:
    case 1:
        print("Result:", add(a, b))
    case 2:
        print("Result:", sub(a, b))
    case 3:
        print("Result:", mul(a, b))
    case 4:
        print("Result:", div(a, b))
    case _:
        print("Invalid choice!")
