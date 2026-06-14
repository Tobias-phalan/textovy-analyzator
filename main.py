TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
Fossil Butte is a ruggedly impressive
topographic feature that rises sharply
some 1000 feet above Twin Creek Valley
to an elevation of more than 7500 feet
above sea level. The butte is located just
north of US 30 and the Union Pacific Railroad,
which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
red, purple, yellow and gray beds of the Wasatch
Formation. Eroded portions of these horizontal
beds slope gradually upward from the valley floor
and steepen abruptly. Overlying them and extending
to the top of the butte are the much steeper
buff-to-white beds of the Green River Formation,
which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
a portion of the largest deposit of freshwater fish
fossils in the world. The richest fossil fish deposits
are found in multiple limestone layers, which lie some
100 feet below the top of the butte. The fossils
represent several varieties of perch, as well as
other freshwater genera and herring similar to those
in modern oceans. Other fish such as paddlefish,
garpike and stingray are also present.'''
]

USERS = {"bob": "123", "ann": "pass123",
         "mike": "password123", "liz": "pass123"}

username = input("username:")
password = input("password:")

if USERS.get(username) != password:
    print("unregistered user, terminating the program..")
    exit()

print("-" * 40)
print(f"Welcome to the app, {username}")
print(f"We have {len(TEXTS)} texts to be analyzed.")
print("-" * 40)

choice = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")

if not choice.isdigit():
    print("invalid input, terminating the program..")
    exit()

number = int(choice)
if number < 1 or number > len(TEXTS):
    print("number out of range, terminating the program..")
    exit()

words = TEXTS[number - 1].split()

titlecase = uppercase = lowercase = numeric = total = 0
lengths = {}

for word in words:
    clean = word.strip(".,!?;:'\"()")
    if word.isdigit():
        numeric += 1
        total += int(word)
    else:
        if word.istitle():
            titlecase += 1
        if word.isupper():
            uppercase += 1
        if word.islower():
            lowercase += 1
    length = len(clean)
    lengths[length] = lengths.get(length, 0) + 1

print("-" * 40)
print(f"There are {len(words)} words in the selected text.")
print(f"There are {titlecase} titlecase words.")
print(f"There are {uppercase} uppercase words.")
print(f"There are {lowercase} lowercase words.")
print(f"There are {numeric} numeric strings.")
print(f"The sum of all the numbers {total}")
print("-" * 40)
print("LEN| OCCURRENCES" + " " * 9 + "|NR.")
print("-" * 40)

for length in sorted(lengths):
    count = lengths[length]
    print(f"{length:<2}|{'*' * count:<20}|{count}")
