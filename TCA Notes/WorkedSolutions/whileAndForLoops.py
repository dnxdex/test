[ week3/while_loops.py]
# Ask user for number of apples
print("How many apples should I remove?")
apples_to_remove = int(input())
# Declare a control variable
apples_removed = 0
# Remove apples
print()
while apples_removed < apples_to_remove:
print("Removed apple.")
apples_removed = apples_removed + 1
[ week3/while_loops.py]
# Ask user for number of obstacles
print("How many obstacles should I avoid?")
obstacles_to_avoid = int(input())
# Declare a control variable
obstacles_avoided = 0
# Avoid obstacles
print()
while obstacles_avoided < obstacles_to_avoid:
print("Avoiding...", end="")
obstacles_avoided = obstacles_avoided + 1
print(f"Done! {obstacles_avoided} obstacles avoided.")
[ week3/while_loops.py]
# Ask user for number of bars
print("How many bars should be charged?")
bars_to_charge = int(input())
# Declare a control variable
bars_charged = 0
# Display bars
print()
while bars_charged < bars_to_charge:
bars_charged = bars_charged + 1
print(f"Charging: {'█' * bars_charged}")
print("The battery is fully charged.")
[ week3/while_loops.py ]
# Ask user for phrase
print("Please enter a phrase?")
phrase = input()
# Declare a control variable
hellos = 0
# Display hi
print()
while hellos < len(phrase):
print("Hi ", end="")
hellos = hellos + 1
[ week3/while_loops.py]
# Display start message
print("Calculating the sum of the first 100 numbers...")
# Declare a control variable
number = 1
# Calculate sum of first 100 numbers
total = 0
while number <= 100:
total = total + number
number = number + 1
# Display result
print(f"...Done! The answer is {total}")
[ week3/while_loops.py ]
# Ask user for number
print("How many numbers should I sum up?")
number_to_sum = int(input())
# Declare a control variable
summed = 0
# Display blank line
print()
# Sum numbers
total = 0
while summed < number_to_sum:
print(f"Please enter number {summed} of {number_to_sum}:")
number = int(input())
total = total + number
summed = summed + 1
# Display result
print(f"The answer is {total}.")
[ week3/for_loops.py ]
# Ask user for number of mountains
print("How many mountains should I display?")
mountains = int(input())
# Display mountains
print("Displaying...")
for mountain in range(mountains):
print("""
__
/ \\_
/^ \\
/ ^ \\
_
_/ ^ ^ ^\\
/ ^ ^ \\
""")
[ week3/for_loops.py ]
# Ask user for distance
print("How far are we from the target?")
distance = int(input())
# Display count down
print()
for count in range(distance, 0, -1):
print(f"{count} steps remaining")
print("Target achieved!")
[ week3/for_loops.py]
# Ask user for brightness level
print("What level of brightness is required?")
brightness_desired = int(input())
# Adjust brightness
print("\nAdjusting brightness...\n")
for brightness in range(2, brightness_desired + 1, 2):
print(f"Brightness level: {'*' * brightness}")
print("Complete!")
[ week3/for_loops.py ]
# Ask user for word
print("What word do you see?")
word = input()
print("\nDisplaying index positions...\n")
for count in range(0, len(word), 1):
print(f"index {count"}:", word[count])
[ week3/for_loops.py ]
# Ask user for phrase
print("What phrase do you want to see in reverse?")
phrase = input()
print("\nReversing...")
print("The phrase is ", end="")
for position in range(len(phrase) - 1, -1, -1):
print(phrase[position], end="")
[ week3/for_loops.py ]
# Ask user for phrase
print("What phrase do you see?")
phrase = input()
print("\nOutputting...")
print("The phrase is:")
for letter in phrase:
print(letter)
[ week3/nested_loops.py ]
# Ask user for columns and rows
print("How many rows should I have?")
rows = int(input())
print("How many columns should I have?")
columns = int(input())
# Display grid
for row in range(0, rows, 1):
for column in range(0, columns, 1):
print(":-)", end="")
print()
[ week3/nested_loops.py ]
Solution where we remember the positions of the markers:
# Ask user for sequence and marker
print("Please enter a sequence:")
sequence = input()
print("Please enter the character for the marker:")
marker = input()
# Find markers
marker1_position = -1
marker2_position = -1
for position in range(0, len(sequence), 1):
letter = sequence[position]
if letter == marker:
if (marker1_position == -1):
marker1_position = position
else:
marker2_position = position
# Display result
print(f"The distance between the markers is {marker2_position -
marker1_position - 1}.")
Alternative solution where we remember whether we are counting. Also reduces
nesting:
# Ask user for sequence and marker
print("Please enter a sequence:")
sequence = input()
print("Please enter the character for the marker:")
marker = input()
# Find markers
is_counting = False
count = 0
for character in sequence:
if (is_counting == False) and (character == marker):
print("Found first marker")
is_counting = True
elif (is_counting == True) and (character == marker):
print("Found last marker")
elif is_counting:
count += 1
# Display result
print(f"The distance between the markers is {count}")
C