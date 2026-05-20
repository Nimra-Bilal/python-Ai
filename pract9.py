hindi_dict = {
    "namaste": "hello",
    "dhanyawad": "thank you",
    "pyar": "love",
    "ghar": "home",
    "khushi": "happiness",
    "dukh": "sadness"
}

while True:
    word = input("\nEnter Hindi word (or 'exit' to quit): ").lower()
    if word == 'exit':
        break
    if word in hindi_dict:
        print(f"English: {hindi_dict[word]}")
    else:
        print("Word not found in dictionary!") 


numbers = set()

for i in range(8):
    num = int(input(f"Enter number {i+1}: "))
    numbers.add(num)

print("Unique numbers:", numbers)



s = {18, "18"}
print(s)        # {18, '18'}
print(len(s))   # 2



s = set()
s.add(20)
s.add(20.0)
s.add('20')

print(s)        # {20, '20'}   ← 20 and 20.0 are considered same
print(len(s))   # 2