[ week2/if_statements.py ]
# Ask user for the type of book
print("What type of book is this?")
book_type = input()
# Determine if the book is an adventure book
if book_type == "adventure":
print("I like adventure books!")
# Display message
print("Finished reading book.")
[ week2/if_statements.py ]
# Ask user for the type of activity
print("Please enter the activity to be performed.")
activity = input()
# Determine if the activity is calculate
if activity == "calculate":
print("Performing calculations...")
else:
print("Performing activity...")
# Display message
print("Activity completed.")
[ week2/if_statements.py ]
# Ask user for the direction
print("Towards which direction should I go (up, down, left or right)?")
direction = input()
# Determine which message to display
if direction == "up":
print("I am moving in the upward direction!")
elif direction == "down":
print("I am moving in the downward direction!")
elif direction == "left":
print("I am moving in the leftward direction!")
elif direction == "right":
print("I am moving in the rightward direction!")
else:
print("Not sure which direction to move!")
[ week2/if_statements.py ]
# Ask user for a number
print("Please enter a whole number.")
number = int(input())
# Display relevant message
if number % 2 == 0:
print(f"The number {number} is an even number.")
else:
print(f"The number {number} is an odd number.")
[ week2/if_statements.py ]
# Ask user for the direction
print("Please enter the first number.")
first_number = int(input())
print("Please enter the second number.")
second_number = int(input())
# Determine which message to display
if first_number < second_number:
print("The first number is the smallest.")
elif first_number > second_number:
print("The second number is the smallest.")
else:
print("The two numbers are equal.")
[ week2/if_statements.py ]
# Ask user for numbers
print("Please enter the first whole number?")
first_number = int(input())
print("Please enter the second whole number?")
second_number = int(input())
print("Please enter the third whole number?")
third_number = int(input())
even_numbers = 0
odd_numbers = 0
# Determine which numbers are even and which are odd
if first_number % 2 == 0:
even_numbers = even_numbers + 1
else:
odd_numbers = odd_numbers + 1
if second_number % 2 == 0:
even_numbers = even_numbers + 1
else:
odd_numbers = odd_numbers + 1
if third_number % 2 == 0:
even_numbers = even_numbers + 1
else:
odd_numbers = odd_numbers + 1
# Display result
print(f"There were {even_numbers} even and {odd_numbers} odd numbers.")
[ week2/nested_if.py ]
# Ask user for book details
print("What type of cover does this book have?")
cover_type = input()
# Display appropriate message
if cover_type == "soft":
print("Is the book perfect-bound?")
perfect_bound = input()
if perfect_bound == "yes":
print("Soft cover, perfect bound books are very popular!")
else:
print("Soft covers with coils or stitches are great for short books")
else:
print("Books with hard covers can be more expensive!")
[ week2/nested_if.py ]
# Ask user for place
print("Where should I look?")
place = input()
# Check the bedroom
if place == "in the bedroom":
print("Where in the bedroom should I look?")
bedroom_place = input()
if bedroom_place == "under the bed":
print("Found some shoes but no phone")
else:
print("Found some mess but no phone.")
# Check the bathroom
elif place == "in the bathroom":
print("Where in the bathroom should I look?")
bathroom_place = input()
if bathroom_place == "in the bathtub":
print("Found a rubber duck but no phone")
else:
print("Found some stuff but no phone.")
# Check the living room
elif place == "in the living room":
print("Where in the living room should I look?")
lab_place = input()
if lab_place == "on the table":
print("Yes! I found my phone!")
else:
print("Found some stuff but no phone.")
# Handle unknown place
else:
print("I am not sure where that place is located.")
[ week2/multiple_conditions.py ]
# Ask user for the type of adventure
print("What type of adventure should I have?")
adventure_type = input()
# Determine what message to display
if (adventure_type == "scary") or (adventure_type == "short"):
print("Entering the dark forest!")
elif (adventure_type == "safe") or (adventure_type == "long"):
print("Taking the safe route!")
else:
print("Not sure which route to take.")
[ week2/multiple_conditions.py]
# Ask user for what they saw and heard
print("What did I hear?")
hear = input()
print("What did I see?")
see = input()
# Determine what message to display
if (hear == "grr") and (see == "two red eyes"):
print("There is a scary creature. I should get out of here!")
else:
print("I am a little scared but I will continue.")