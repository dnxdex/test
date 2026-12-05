[ week9/human.py ]
class Human:
# class (constant) attribute
MAX_ENERGY = 100
# initialiser
def __init__(self, name="Human", age=0):
self.name = name
self.age = age
self.energy = Human.MAX_ENERGY
# magic methods
def __repr__(self):
return f'human(name={self.name}, age={self.age},
energy={self.energy})'
def __str__(self):
return f'My name is {self.name} and I am {self.age} years old
and my energy is {self.energy}.'
# instance methods
def display(self):
print(f"I am {self.name}")
def grow(self):
self.age += 1
def eat(self, amount):
potential_energy = self.energy + amount
if potential_energy > Human.MAX_ENERGY:
self.energy = Human.MAX_ENERGY
return potential_energy - self.energy
else:
self.energy = potential_energy
return 0
def move(self, distance):
potential_energy = self.energy - distance
if potential_energy < 0:
self.energy = 0
return self.energy - abs(potential_energy)
else:
self.energy = potential_energy
return 0
if __name__ == "__main__":
human = Human()
print(repr(human))
human.move(10)
print(repr(human))
human.eat(5)
print(repr(human))
human.eat(20)
print(repr(human))
[ week9/robot.py ]
class Robot:
# class attribute
laws = "Protect, Obey and Survive"
# class (constant) attribute
MAX_ENERGY = 100
# A static method
@staticmethod
def the_laws():
print(Robot.laws)
# An initialiser (special instance method)
def __init__(self, name="Robot", age=0):
# An instance attribute
self.name = name
self.age = age
self.energy = Robot.MAX_ENERGY
def __repr__(self):
return f'robot(name={self.name}, age={self.age},
energy={self.energy})'
def __str__(self):
return f'My name is {self.name} and I am {self.age} years old
and my energy is {self.energy}.'
# An instance method
def display(self):
print(f"I am {self.name}")
def eat(self, amount):
potential_energy = self.energy + amount
if (potential_energy > Robot.MAX_ENERGY):
self.energy = Robot.MAX_ENERGY
return potential_energy - self.energy
else:
self.energy = potential_energy
return 0
def grow(self):
self.age += 1
def move(self, distance):
potential_energy = self.energy - distance
if (potential_energy < 0):
self.energy = 0
return self.energy - abs(potential_energy)
else:
self.energy = potential_energy
return 0
if (__name__ == "__main__"):
robot = Robot()
Robot.the_laws()
print(repr(robot))
robot.move(10)
print(repr(robot))
robot.eat(5)
print(repr(robot))
robot.eat(20)
print(repr(robot))
[ week9/planet.py ]
from human import Human
from robot import Robot
class Planet:
def __init__(self, name):
self.name = name
self.inhabitants = {
'humans':[],
'robots':[]
}
def __repr__(self):
return f"planet(humans={self.inhabitants['humans']},
robots={self.inhabitants['robots']})"
def __str__(self):
return f"This planet has {len(self.inhabitants['humans'])}
humans and {len(self.inhabitants['robots'])} robots."
def add_human(self, human):
self.inhabitants['humans'].append(human)
def add_robot(self, robot):
self.inhabitants['robots'].append(robot)
def remove_human(self, human):
self.inhabitants['humans'].remove(human)
def remove_robot(self, robot):
self.inhabitants['robots'].remove(robot)
if (__name__ == "__main__"):
planet = Planet("Earth")
print(repr(planet))
prins = Human("Prins")
planet.add_human(prins)
print(repr(planet))
print(planet)
[ week9/universe.py ]
from planet import Planet
from robot import Robot
from human import Human
import matplotlib.pyplot as plt
import random
class Universe:
def __init__(self):
self.planets = []
def __repr__(self):
return f"universe(planets={self.planets})"
def __str__(self):
return f"The universe contains {len(self.planets)} planets."
def generate(self):
for generated_num in range(random.randint(1, 10)):
# create a new planet using the number from the above
for loop as a name
planet = Planet(f"planet {generated_num}")
# populate with random humans and robots
for index in range(random.randint(1, 10)):
robot = Robot(f"Robot{index}")
planet.add_robot(robot)
for index in range(random.randint(1, 10)):
human = Human(f"Human{index}")
planet.add_human(human)
# add to list of planets
self.planets.append(planet)
def show_populations(self, selection):
x_values = []
y_values = []
for planet in self.planets:
x_values.append(planet.name)
if selection == "humans":
y_values.append(len(planet.inhabitants['humans']))
else:
y_values.append(len(planet.inhabitants['robots']))
plt.bar(x_values, y_values)
plt.tight_layout()
plt.show()
if __name__ == "__main__":
universe = Universe()
universe.generate()
universe.show_populations("humans")
universe.show_populations("robots")
Originally created by Prins Butt, updated and modified by Darren Cunningham.