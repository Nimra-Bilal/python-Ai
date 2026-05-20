fruits = []

for i in range(7):
    fruit = input(f"Enter fruit {i+1}: ")
    fruits.append(fruit)

print("List of fruits:", fruits)

marks = []

for i in range(6):
    mark = int(input(f"Enter marks of student {i+1}: "))
    marks.append(mark)

marks.sort()
print("Marks in sorted order:", marks)

# Example: Tuple is immutable
t = (1, 2, 3)
print("Original tuple:", t)

# Trying to change an element
try:
    t[0] = 99
except TypeError as e:
    print("Error:", e)
    print("Tuples are immutable. Type cannot be changed.")

    numbers = []

for i in range(4):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

total = sum(numbers)
print("Sum of the list:", total)

a = (7, 0, 8, 0, 0, 9)

zero_count = a.count(0)
print("Number of zeros in the tuple:", zero_count)

