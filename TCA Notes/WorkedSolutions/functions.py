[ week4/built_in_functions.py ]
print("Program Started!")
print("Please enter a standard character:")
character = input()
if len(character) == 1:
print(f"The ASCII code for {character} is {ord(character)}")
else:
print("A single character was expected.")
print("Program Ended!")
[ week4/built_in_functions.py ]
print("Program Started!")
print("Please enter an ASCII code:")
code = int(input())
if code >= 32 and code <= 126:
print(f"The character represented by the ASCII value {code} is:
{chr(code)}")
else:
print("The character cannot be displayed.")
print("Program Ended!")
[ week4/custom_functions.py ]
# The function
def listen():
# Ask user for the sound
print("What sound did you hear?")
sound = input()
# Display message
print(f"That was a loud {sound}!")
# Call to function
listen()
[ week4/custom_functions.py ]
# The function
def identify():
# Ask user for what lies ahead
print("What lies before us?")
response = input()
# Display message
if response == "a large boulder":
print("It's time to run!")
else:
print("We will be fine.")
# Call to function
identify()
[ week4/custom_functions.py ]
# The function with a single parameter named 'plan'
def escape_by(plan):
# Determine which message to display
if plan == "jumping over":
print("We cannot escape that way! The boulder is too big!")
elif plan == "running around":
print("We cannot escape that way! The boulder is moving too fast!")
elif plan == "cross bridge ahead":
print("That might just work! Let's go!")
else:
print("Not sure about that plan!")
# Calls to the function
escape_by("jumping over")
escape_by("running around")
escape_by("cross bridge ahead")
[ week4/custom_functions.py ]
def cross_bridge(steps):
# Display each step
for step in range(steps):
print("Crossed step.")
# Display message
if steps > 5:
print("The bridge is collapsing!")
else:
print("We must keep going!")
# calls to function
cross_bridge(3)
cross_bridge(6)
[ week4/custom_functions.py ]
def climb_ladder(steps_remaining, steps_crossed):
# Compare and display a suitable message
if steps_remaining > steps_crossed:
print("Still some way to go!")
else:
print("We are almost there!")
# calls to function
climb_ladder(5, 2)
climb_ladder(2, 5)
[ week4/multiple_functions.py ]
def display_ladder(steps):
# Display each step
for step in range(steps):
print("| |")
print("***")
# Display bottom of ladder
print("| |")
def create_ladder():
print("How many steps remain?")
steps = int(input())
display_ladder(steps)
create_ladder()
[ week4/multiple_functions.py ]
def sum_weights(person_weight, inventory_weight):
total_weight = person_weight + inventory_weight
return total_weight
def calc_avg_weight(person_weight, inventory_weight):
avg_weight = sum_weights(person_weight, inventory_weight) / 2
return avg_weight
def run():
# retrieve required user data
print("What is the weight of the person?")
person_weight = float(input())
print("What is the weight of their inventory?")
inventory_weight = float(input())
print("What would you like to calculate (sum or average)?")
action = input()
# determine and carry out action
if action == "sum":
answer = sum_weights(person_weight, inventory_weight)
print(f"The sum of weights is {answer:.2f}")
elif action == "average":
answer = calc_avg_weight(person_weight, inventory_weight)
print(f"The average weight is {answer:.2f}")
else:
print("I am not sure what you would like to do.")
# call to function
run()
[ week4/multiple_functions.py ]
def display_box(word):
num_dashes = 4 + len(word)
print("
-
" * num_dashes)
print(f"| {word} |")
print("
-
" * num_dashes)
def display_lower_case(word):
print(word.lower())
def display_upper_case(word):
print(word.upper())
def display_mirrored(word):
mirrored = ""
for letter in reversed(word):
mirrored += letter
print(f"{word} | {mirrored}")
def display_repeated(word):
print("How many times should the word be displayed?")
repetitions = int(input())
for repetition in range(repetitions):
# even repetition
if (repetition % 2 == 0):
print(display_lower_case(word))
# odd repetition
else:
print(display_upper_case(word))
def run():
print("Please enter a word:")
word = input()
# get the user's selection
print("What would you like to do with this word?")
print("[1] Display in a box")
print("[2] Display lower-case")
print("[3] Display upper-case")
print("[4] Display mirrored")
print("[5] Display repeated")
print("[6] Quit")
response = int(input())
# determine and execute action
if response == 1:
display_box(word)
elif response == 2:
display_lower_case(word)
elif response == 3:
display_upper_case(word)
elif response == 4:
display_mirrored(word)
elif response == 5:
display_repeated(word)
else:
print("Unknown option.")
run()
Extending the solution
We can extend our solution to use a loop so that the program will continue until the
user quits.
The loop in this question can be implemented in a number of ways including:
1) if we had a fixed number of iterations then we could use a for loop or a while loop
e.g.
iterations = 0
while iterations < max_iterations:
# do something
iterations += 1
2) However, for this question we need to continue looping until the user quits which is
not a fixed number of iterations. In this case, we can use a variable to track if we
should continue looping. This is a boolean.
is_looping = True
while is_looping == True:
...
elif user_response == "quit":
is_looping = False
...
3) As is_looping is a boolean, we can simplify the loop condition as follows:
is_looping = True
while is_looping:
...
elif user_response == "quit":
is_looping = False
...
4) We can break out of a loop using the keyword break. We can create a loop that
continues to repeat until we break out of by setting its condition to True. We can
therefore create a loop as follows:
while(True):
...
elif user_reponse == "quit":
break
...
Hence, a solution for the question is as follows:
def display_box(word):
num_dashes = 4 + len(word)
print("
-
" * num_dashes)
print(f"| {word} |")
print("
-
" * num_dashes)
def display_lower_case(word):
print(word.lower())
def display_upper_case(word):
print(word.upper())
def display_mirrored(word):
mirrored = ""
for letter in reversed(word):
mirrored += letter
print(f"{word} | {mirrored}")
def display_repeated(word):
print("How many times should the word be displayed?")
repetitions = int(input())
for repetition in range(repetitions):
# even repetition
if (repetition % 2 == 0):
print(display_lower_case(word))
# odd repetition
else:
print(display_upper_case(word))
def run():
print("Please enter a word:")
word = input()
is_looping = True
while(is_looping):
# get the user's selection
print("What would you like to do with this word?")
print("[1] Display in a box")
print("[2] Display lower-case")
print("[3] Display upper-case")
print("[4] Display mirrored")
print("[5] Display repeated")
print("[6] Quit")
response = int(input())
# determine and execute action
if response == 1:
display_box(word)
elif response == 2:
display_lower_case(word)
elif response == 3:
display_upper_case(word)
elif response == 4:
display_mirrored(word)
elif response == 5:
display_repeated(word)
elif response == 6:
is_looping = False
else:
print("Unknown option.")
run()
[ week4/module_tasks.py ]
Using a variable to track when the user makes the right guess:
import random
print("Please enter the minimum value:")
min_value = int(input())
print("Please enter the maximum value:")
max_value = int(input())
random_number = random.randrange(min_value, max_value)
print(f"I am thinking of a number between {min_value} and {max_value}.")
print("Can you guess what it is?")
guessed_correctly = False
while not guessed_correctly:
print("Please enter a number:")
guess = int(input())
if guess == random_number:
print("Congratulations! You guessed the correct answer!")
guessed_correctly = True
elif guess < random_number:
print("Guess higher")
else:
print("Guess lower")
print("Game over!")
Alternative Solution: Using an infinite loop and break statement:
import random
print("Please enter the minimum value:")
min_value = int(input())
print("Please enter the maximum value:")
max_value = int(input())
random_number = random.randrange(min_value, max_value)
print(f"I am thinking of a number between {min_value} and {max_value}.")
print("Can you guess what it is?")
while(True):
print("Please enter a number:")
guess = int(input())
if guess == random_number:
print("Congratulations! You guessed the correct answer!")
break
elif guess < random_number:
print("Guess higher")
else:
print("Guess lower")
print("Game over!")