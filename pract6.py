# Program to add two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

sum = num1 + num2
print("The sum is:", sum) 

# Program to find remainder
num = int(input("Enter the number: "))
z = int(input("Enter the value of z: "))

remainder = num % z
print("The remainder when", num, "is divided by", z, "is:", remainder)

# Checking type of input
var = input("Enter anything: ")

print("The value is:", var)
print("The data type is:", type(var))

a = 34
b = 80

if a > b:
    print("Yes, a is greater than b")
else:
    print("No, a is not greater than b")

# Direct comparison
print("Is a > b?", a > b)

# Program to find average
num3 = float(input("Enter first number: "))
num4 = float(input("Enter second number: "))

average = (num3 + num4) / 2
print("The average is:", average)

# Program to calculate square
number = float(input("Enter a number: "))

square = number ** 2
print("The square of", number, "is:", square)