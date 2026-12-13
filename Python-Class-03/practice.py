# Mini Project Calculator

# Build a calculator that can perform following operations:
#   a + b
#   a - b
#   a * b
#   a % b
#   a ** b

a = int (input ("Enter first number: "))
b = int (input ("Enter second number: "))

operation = input ("Enter the operation: ")

if (operation == "+"):
    print (a + b)
elif (operation == "-"):
    print (a - b)
elif (operation == "*"):
    print (a * b)
elif (operation == "%"):
    print (a % b)
elif (operation == "**"):
    print (a ** b)
else:
    print("Invalid Operation")