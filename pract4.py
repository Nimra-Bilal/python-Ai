# -------------------------------
# VARIABLES + DATA TYPES
# -------------------------------

# integer
a = 10

# float
b = 3.5

# string
name = "Nimra"

# boolean
is_student = True

print("Integer:", a)
print("Float:", b)
print("String:", name)
print("Boolean:", is_student)


# -------------------------------
# VARIABLE RULES (examples)
# -------------------------------

my_age = 20        # correct
_myname = "Alanora"    # correct

# 1name = "Wrong"   ❌ not allowed
# my name = "Wrong" ❌ not allowed


# -------------------------------
# OPERATORS
# -------------------------------

x = 10
y = 5

print("\nOperators:")
print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)
print("Modulus:", x % y)


# -------------------------------
# TYPECASTING
# -------------------------------

num_str = "100"

# convert string to int
num_int = int(num_str)

print("\nTypecasting:")
print("String:", num_str)
print("Converted to int:", num_int)
print("After adding 50:", num_int + 50)

# more conversions
print(float(5))   # int → float
print(str(10))    # int → string


# -------------------------------
# INPUT FROM USER
# -------------------------------

print("\n--- User Input ---")

user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))

print("Hello", user_name)
print("After 5 years your age will be:", user_age + 5)


# -------------------------------
# FINAL COMBINED EXAMPLE
# -------------------------------

print("\n--- Final Example ---")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Sum:", num1 + num2)
print("Difference:", num1 - num2)
print("Product:", num1 * num2)
print("Division:", num1 / num2)