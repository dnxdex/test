[ week7/set_tasks.py ]
def observed():
observations = {"Car", "Sky Scraper", "Sky Scraper", "Bike", "House",
"House"}
return observations
def run_task1():
print(observed())
run_task1()
[ week7/set_tasks.py ]
def observed():
observations = []
for count in range(7):
print("Please enter an observation:")
observations.append(input())
return observations
def run_task2():
print("Counting observations...")
observations = observed()
# populate set
observations_set = set()
for observation in observations:
data = (observation, observations.count(observation))
observations_set.add(data)
# display set
for data in observations_set:
print(f"{data[0]} observed {data[1]} times.")
run_task2()
[ week7/set_tasks.py ]
def observed():
observations = []
for count in range(5):
print("Please enter an observation:")
observations.append(input())
return observations
def remove_observations(observations):
is_running = True
while(is_running):
print("Do you wish to remove an observation (yes/no)?")
response = input()
if (response == "yes"):
print("Please enter the observation you wish to remove")
observation = input()
observations.remove(observation)
else:
is_running = False
def run_task3():
observations = observed()
remove_observations(observations)
# populate set
observations_set = set()
for observation in observations:
data = (observation, observations.count(observation))
observations_set.add(data)
# display set
for data in sorted(observations_set):
print(f"{data[0]} observed {data[1]} times.")
run_task3()
[ week7/dictionary_tasks.py ]
def pattern():
sequences = {"Short Sequence":3, "Medium Sequence":2, "Long Sequence":1}
return sequences
def run():
print(pattern())
run()
[ week7/dictionary_tasks.py ]
def pattern():
sequences = {"Short Sequence":3, "Medium Sequence":2, "Long Sequence":1}
return sequences
def display_keys(data):
print("Keys:")
for key in data:
print(key)
print()
def display_values(data):
print("Values:")
for value in data.values():
print(value)
print()
def display_pairs(data):
print("Pairs:")
for key, value in data.items():
print(f"{key}: {value}")
print()
def run():
data = pattern()
print(f"Dictionary:\n{data}")
display_keys(data)
display_values(data)
display_pairs(data)
run()
[ week7/dictionary_tasks.py ]
def short_pattern():
pattern = {"sequence":"101", "occurrences":5}
return pattern
def medium_pattern():
pattern = {"sequence":"111000", "occurrences":25}
return pattern
def long_pattern():
pattern = {"sequence":"1100110011001100", "occurrences":50}
return pattern
def run_task3():
print("Analysing patterns...")
patterns = {
"short sequence":short_pattern(),
"medium sequence":medium_pattern(),
"long sequence":long_pattern()
}
for key, value in patterns.items():
print(f"{key}: {value}")
run_task3()
[ week7/json_tasks.py ]
import json
def read(file_path):
with open(file_path) as file:
data = json.load(file)
place_name = data["location"]
print(f"Place Name: {place_name}")
population_size = data["population"]
print(f"Population Size: {population_size}")
for bot in data["bots"]:
name = bot["name"]
stats = bot["stats"]
print(f"{name} has the following stats: {stats}")
def run():
read("futurama.json")
if __name__ == "__main__":
run()
[ week7/json_tasks.py ]
import json
def read_task2(file_path):
print("Reading...", end="")
with open(file_path) as file:
data = json.load(file)
print("Done!")
return data
def save(file_path, data):
print("Exporting...", end="")
with open(file_path, "w") as file:
json.dump(data, file, indent=4)
print("Done!")
def run_task2():
json_data = read_task2("futurama.json")
save("exported.json", json_data)
if __name__ == "__main__":
run()
[ week7/olympics/main.py ]
import csv
import process
import tui
def read_data(file_path):
tui.started(f"Reading data from {file_path}")
data = []
with open(file_path) as csv_file:
csv_reader = csv.reader(csv_file)
next(csv_reader)
for line in csv_reader:
data.append(line)
tui.completed()
return data
def run():
athlete_data = read_data("athlete_events.csv")
while True:
selection = tui.menu()
if selection == "years":
process.list_years(athlete_data)
elif selection == "tally":
process.tally_medals(athlete_data)
elif selection == "team":
process.tally_team_medals(athlete_data)
elif selection == "exit":
break
else:
tui.error("Invalid Selection!")
if __name__ == "__main__":
run()
[ week7/olympics/process.py ]
import tui
COL_MEDAL = 14
COL_TEAM = 6
COL_YEAR = 9
def list_years(data):
tui.started("Listing years")
years = set()
for record in data:
year = record[COL_YEAR]
years.add(year)
tui.display_years(years)
tui.completed()
def tally_medals(data):
tui.started("Tallying medals")
medal_tally = {"Gold": 0, "Silver": 0, "Bronze": 0}
for record in data:
medal = record[COL_MEDAL]
if medal in ("Gold", "Silver", "Bronze"):
medal_tally[medal] += 1
tui.display_medal_tally(medal_tally)
tui.completed()
def tally_team_medals(data):
tui.started("Tallying medals for each team")
medal_tally = {}
for record in data:
team = record[COL_TEAM]
medal = record[COL_MEDAL]
if medal in ("Gold", "Silver", "Bronze"):
if team in medal_tally:
medal_tally[team][medal] += 1
else:
medal_tally[team] = {"Gold": 0, "Silver": 0, "Bronze": 0}
medal_tally[team][medal] += 1
tui.display_team_medal_tally(medal_tally)
tui.completed()
[ week7/olympics/tui.py ]
LINE_WIDTH = 85
def started(msg=""):
output = f"Operation started: {msg}..."
dashes = "-" * LINE_WIDTH
print(f"{dashes}\n{output}\n")
def completed():
dashes = "-" * LINE_WIDTH
print(f"\nOperation completed.\n{dashes}\n")
def error(msg):
print(f"Error! {msg}\n")
def menu():
print(f"""Please select one of the following options:
{"[years]":<10} List unique years
{"[tally]":<10} Tally up medals
{"[team]":<10} Tally up medals for each team
{"[exit]":<10} Exit the program
""")
selection = input("Your selection: ")
return selection.strip().lower()
def display_medal_tally(tally):
print(f"| {'Gold':<10} | {tally['Gold']:<10} |")
print(f"| {'Silver':<10} | {tally['Silver']:<10} |")
print(f"| {'Bronze':<10} | {tally['Bronze']:<10} |")
def display_team_medal_tally(team_tally):
for team, tally in team_tally.items():
print(team)
print(f"\tGold:{tally['Gold']}, Silver:{tally['Silver']},
Bronze:{tally['Bronze']}")
def display_years(years):
sorted_years = sorted(years, reverse=True)
for year in sorted_years:
print(year)
Originally created by Prins Butt, modified and updated by Darren Cunningham.