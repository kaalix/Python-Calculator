# Basic Calculator Program

# Ask the user for two numbers
num1 = float(input("First number: "))
num2 = float(input("Second number: "))

# Ask the user for the operation
operation = input("Enter the operation (+, -, *, /): ")

# Perform the operation
if operation == '+':
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operation == '-':
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == '*':
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == '/':
    if num2 != 0:
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is Invalid.")
else:
    print("Invalid operation. Please choose +, -, *, or /.")