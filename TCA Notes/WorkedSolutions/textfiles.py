[ week6/txt_file_tasks.py ]
import os
def cwd():
path = os.getcwd()
print(f"The current working directory is {path}")
print(f"The directory contains the following:")
for file in os.listdir(path):
print(file)
def run():
print("Processing...")
cwd()
if __name__ == "__main__":
run()
[ week6/txt_file_tasks.py ]
def display_chars(file_path, num_chars):
with open(file_path) as file:
data = file.read(num_chars)
print(data)
def display_line(file_path):
with open(file_path) as file:
data = file.readline().strip()
print(data)
def display_text(file_path):
with open(file_path) as file:
data = file.read()
print(data)
def run_task2():
display_chars("library.txt", 5)
display_line("library.txt")
display_text("library.txt")
if __name__ == "__main__":
run_task2()
[ week6/txt_file_tasks.py ]
def search(file_path):
print("Searching...")
with open(file_path) as file:
for location in file:
print(f"Looked in {location.strip()}")
print("Done!")
def run_task3():
search("library.txt")
if __name__ == "__main__":
run_task3()
[ week6/txt_file_tasks.py ]
def search(file_path):
print("Searching...")
sections = ""
books = "Books:\n"
with open(file_path) as file:
for line in file:
if line.startswith("Section"):
sections += line
else:
books += line
print("Done!")
return f"{sections}\n\n{books}"
def save(file_path, data):
print("Saving...")
with open(file_path, "w") as file:
file.write(data)
print("Done!")
def run():
data = search("books.txt")
save("exported_books.txt", data)
if __name__ == "__main__":
run()
[ week6/csv_tasks.py ]
import csv
def read(file_path):
with open(file_path) as file:
csv_reader = csv.reader(file)
headings = next(csv_reader)
print(f"Headings:\n{headings}")
print("Values:")
for values in csv_reader:
print(values)
def run_task1():
read("clothing.csv")
if __name__ == "__main__":
run_task1()
[ week6/csv_tasks.py ]
import csv
def extract(file_path):
print("Extracting...", end="")
with open(file_path) as file:
csv_reader = csv.reader(file)
next(csv_reader)
names = ""
for values in csv_reader:
names += f"{values[1]}\n"
print("Done!")
print(f"The extracted items are:\n{names}")
def run_task2():
extract("clothing.csv")
if __name__ == "__main__":
run_task2()
[ week6/csv_tasks.py ]
def export(file_path, num_items):
print("Exporting...")
with open(file_path, "a") as file:
for count in range(num_items):
print("Please enter the item id:")
item_id = int(input())
print("Please enter the item name:")
item_name = input()
print("Please enter the item colour:")
item_colour = input()
data = f"{item_id},{item_name},{item_colour}\n"
file.write(data)
print("Done!")
def run_task3():
export("exported_items.csv", 2)
if __name__ == "__main__":
run_task3()
[ week6/titanic/titanic.py ]
import csv
records = []
headings = []
def load_data(file_path):
print("Loading data...", end="")
with open(file_path) as csv_file:
csv_reader = csv.reader(csv_file)
headings = next(csv_reader)
for line in csv_reader:
records.append(line)
print("Done!")
def display_menu():
print(
"""
Please select one of the following options:
[1] Display the names of all passengers
[2] Display the number of passengers that survived
[3] Display the number of passengers per gender
[4] Display the number of passengers per age group
[5] Display the number of survivors per age group"
""")
return int(input())
def display_passenger_names():
print("The names of the passengers are...\n")
for record in records:
passenger_name = record[3]
print(passenger_name)
def display_num_survivors():
num_survived = 0
for record in records:
survival_status = int(record[1])
if survival_status == 1:
num_survived += 1
print(f"{num_survived} passengers survived")
def display_passengers_per_gender():
females = 0
males = 0
for record in records:
gender = record[4]
if gender.lower() == "male":
males += 1
else:
females += 1
print(f"females: {females}, males: {males}")
def display_passengers_per_age_group():
children = adults = elderly = 0
for record in records:
if record[5] != "":
age = float(record[5])
if age < 18:
children += 1
elif age < 65:
adults += 1
else:
elderly += 1
print(f"children: {children}, adults: {adults}, elderly: {elderly}")
def display_survivors_per_age_group():
children = adults = elderly = 0
child_survivors = adult_survivors = elderly_survivors = 0
for record in records:
survived = int(record[1])
if record[5] != "":
age = float(record[5])
if age < 18:
children += 1
if survived == 1:
child_survivors += 1
elif age < 65:
adults += 1
if survived == 1:
adult_survivors += 1
else:
elderly += 1
if survived == 1:
elderly_survivors += 1
print(f"children: {child_survivors}/{children}, adults:
{adult_survivors}/{adults}, elderly: {elderly_survivors}/{elderly}")
def run():
load_data("titanic.csv")
num_records = len(records)
print(f"Successfully loaded {num_records} records.")
selected_option = display_menu()
print(f"You have selection option: {selected_option}\n")
if selected_option == 1:
display_passenger_names()
elif selected_option == 2:
display_num_survivors()
elif selected_option == 3:
display_passengers_per_gender()
elif selected_option == 4:
display_passengers_per_age_group()
elif selected_option == 5:
display_survivors_per_age_group()
else:
print("Error! Option not recognised!")
if __name__ == "__main__":
run()
Originally created by Prins Butt, updated/modified by Darren Cunningham