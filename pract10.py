# =====================================
# 1. Greatest of four numbers
# =====================================
print("\n--- Program 1: Greatest of four numbers ---")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

greatest = a
if b > greatest:
    greatest = b
if c > greatest:
    greatest = c
if d > greatest:
    greatest = d

print("The greatest number is:", greatest)


# =====================================
# 2. Pass/Fail (40% total & 33% in each)
# =====================================
print("\n--- Program 2: Student Pass/Fail ---")
sub1 = float(input("Enter marks in subject 1: "))
sub2 = float(input("Enter marks in subject 2: "))
sub3 = float(input("Enter marks in subject 3: "))

total_percent = (sub1 + sub2 + sub3) / 3

if sub1 >= 33 and sub2 >= 33 and sub3 >= 33 and total_percent >= 40:
    print("Pass")
else:
    print("Fail")


# =====================================
# 3. Spam comment detection
# =====================================
print("\n--- Program 3: Spam Detector ---")
comment = input("Enter your comment: ").lower()

if ("make a lot of money" in comment or
    "buy now" in comment or
    "subscribe this" in comment or
    "click this" in comment):
    print("Spam detected!")
else:
    print("Not spam.")


# =====================================
# 4. Username length < 10 characters?
# =====================================
print("\n--- Program 4: Username Length Check ---")
username = input("Enter username: ")

if len(username) < 10:
    print("Username has less than 10 characters.")
else:
    print("Username has 10 or more characters.")


# =====================================
# 5. Name present in a list or not
# =====================================
print("\n--- Program 5: Search Name in List ---")
names_list = ["Alice", "Bob", "Charlie", "David", "Emma"]
name_to_check = input("Enter a name to search: ")

if name_to_check in names_list:
    print("Name found in the list.")
else:
    print("Name not found.")


# =====================================
# 6. Grade from marks (Ex, A, B, C, D, F)
# =====================================
print("\n--- Program 6: Grade Calculator ---")
marks = float(input("Enter your marks: "))

if marks >= 90:
    print("Grade: Ex")
elif marks >= 80:
    print("Grade: A")
elif marks >= 70:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 50:
    print("Grade: D")
else:
    print("Grade: F")


# =====================================
# 7. Check if a post mentions "Harry"
# =====================================
print("\n--- Program 7: Detect 'Harry' in Post ---")
post = input("Enter the post text: ").lower()

if "harry" in post:
    print("The post is talking about Harry.")
else:
    print("The post does not talk about Harry.")