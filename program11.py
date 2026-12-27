import mymath
# a. Factorial using a function
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact
# b. Simple interest using a function with default arguments
def simple_interest(principal, time=1, rate=8.5):
    return (principal * time * rate) / 100
# c. Lambda function to find the square of a number
square = lambda x: x * x
print("--- a. Factorial ---")
n = int(input("Enter a number: "))
print("Factorial of", n, "=", factorial(n))
print("\n--- b. Simple Interest ---")
p = float(input("Enter the principal amount: "))
t = float(input("Enter the time in years: "))
print("SI with default rate (8.5%) =", simple_interest(p, t))
print("SI with default time and rate (1 yr) =", simple_interest(p))
print("SI with rate 10% =", simple_interest(p, t, 10))
print("\n--- c. Lambda Function ---")
x = int(input("Enter a number to square: "))
print("Square of", x, "=", square(x))
print("\n--- d. Using the mymath module ---")
a = float(input("Enter the first number : "))
b = float(input("Enter the second number: "))
print("Addition :", mymath.add(a, b))
print("Subtraction :", mymath.subtract(a, b))
print("Multiplication :", mymath.multiply(a, b))
print("Division :", mymath.divide(a, b))
