# Program 1: Greet user with Good Afternoon
name = input("Enter your name: ")

print("Good Afternoon, " + name)
# OR using f-string (modern way)
print(f"Good Afternoon, {name}")

# Program 2: Letter Template
yname = input("Enter your name: ")
date = input("Enter the date: ")

letter = f'''
Dear {yname},

You are selected!

{date}
'''

print(letter)

# Program 3: Detect Double Space
string = input("Enter a string: ")

if "  " in string:
    print("Double space detected in the string!")
else:
    print("No double space found.")

    # Program 4: Replace Double Space with Single Space
ystring = input("Enter a string: ")

# Replace double spaces with single space
updated_string = ystring.replace("  ", " ")

print("Original string:", ystring)
print("After removing double spaces:", updated_string)

# Program 5: Format letter using escape sequences
yletter = "Dear Harry,\nthis python course is nice.\nThanks!"

print(yletter)

text = input("Enter text: ")

if "  " in text:
    print("Double space found!")
    text = text.replace("  ", " ")
    print("After fixing:", text)
else:
    print("No double space found.")