# Beginner-friendly calculator
# Practise input, type conversion, conditions, and arithmetic.

first = float(input("Enter the first number: "))
operator = input("Choose an operator (+, -, *, /): ").strip()
second = float(input("Enter the second number: "))

if operator == "+":
    print("Result:", first + second)
elif operator == "-":
    print("Result:", first - second)
elif operator == "*":
    print("Result:", first * second)
elif operator == "/":
    if second == 0:
        print("Error: division by zero is not allowed.")
    else:
        print("Result:", first / second)
else:
    print("Invalid operator. Choose +, -, *, or /.")
