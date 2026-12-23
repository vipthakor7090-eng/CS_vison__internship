# Question 1: Accept user's name, age, and educational details
name = input("Enter your name: ")
age = int(input("Enter your age: "))
education = input("Enter your educational qualification: ")

# Question 2: Display the entered information
print("Name:", name)
print("Age:", age)
print("Education:", education)

# Question 3: Perform basic arithmetic operations
a = 10
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)

# Question 4: Simple calculator using user input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print("Result:", num1 + num2)
elif op == "-":
    print("Result:", num1 - num2)
elif op == "*":
    print("Result:", num1 * num2)
elif op == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")