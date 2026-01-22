# Addition
def add(a, b):
    return a + b

# Subtraction
def subtract(a, b):
    return a - b

# Multiplication
def multiply(a, b):
    return a * b

# Division (returns float)
def divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a / b

# Floor Division (integer quotient)
def floor_divide(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a // b

# Modulus (remainder)
def modulus(a, b):
    if b == 0:
        return "Error: Division by zero"
    return a % b

# Exponentiation (power)
def power(a, b):
    return a ** b
