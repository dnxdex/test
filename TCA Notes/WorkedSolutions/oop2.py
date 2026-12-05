[ oop/human.py ]
from inhabitant import Inhabitant
class Human(Inhabitant):
def __init__(self, name="Human", age=0):
super().__init__(name, age)
def __repr__(self):
return f'human(name={self.name}, age={self.age},
energy={self.energy})'
def __str__(self):
return f'My name is {self.name} and I am {self.age} years old
and my energy is {self.energy}.'
def display(self):
print(f"I am {self.name}")
if (__name__ == "__main__"):
human = Human()
print(repr(human))
human.move(10)
print(repr(human))
human.eat(5)
print(repr(human))
human.eat(20)
print(repr(human))
[ oop/robot.py ]
from inhabitant import Inhabitant
class Robot(Inhabitant):
# class attribute
laws = "Protect, Obey and Survive"
# A static method
@staticmethod
def the_laws():
print(Robot.laws)
# An initialiser (special instance method)
def __init__(self, name="Robot", age=0):
super().__init__(name, age)
def __repr__(self):
return f'robot(name={self.name}, age={self.age},
energy={self.energy})'
def __str__(self):
return f'My name is {self.name} and I am {self.age} years old
and my energy is {self.energy}.'
def display(self):
print(f"I am {self.name}")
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
[ oop/alien.py ]
from inhabitant import Inhabitant
class Alien(Inhabitant):
def __init__(self):
self.technology = []
def __str__(self):
return f"Alien has: {self.technology}."
def __repr__(self):
return f"alien(technology={self.technology})"
def pickup(self, tech):
self.technology.append(tech)
def drop(self, tech):
self.technology.remove(tech)
if __name__ == "__main__":
alien = Alien()
print(repr(alien))
[ oop/inhabitant.py ]
from abc import ABC
class Inhabitant(ABC):
MAX_ENERGY = 100
def __init__(self, name="Inhabitant", age=0):
self.name = name
self.age = age
self.energy = Inhabitant.MAX_ENERGY
def grow(self):
self.age += 1
def eat(self, amount):
potential_energy = self.energy + amount
if (potential_energy > Inhabitant.MAX_ENERGY):
self.energy = Inhabitant.MAX_ENERGY
return potential_energy - self.energy
else:
self.energy = potential_energy
return 0
def move(self, distance):
potential_energy = self.energy - distance
if (potential_energy < 0):
self.energy = 0
return self.energy - abs(potential_energy)
else:
self.energy = potential_energy
return 0
[ oop/planet.py ]
from human import Human
from robot import Robot
class Planet:
def __init__(self):
self.inhabitants = []
def __repr__(self):
return f"planet(inhabitants={self.inhabitants})"
def __str__(self):
return f"This planet has {len(self.inhabitants)} inhabitants."
def add(self, inhabitant):
self.inhabitants.append(inhabitant)
def remove(self, inhabitant):
self.inhabitants.remove(inhabitant)
if (__name__ == "__main__"):
planet = Planet()
print(repr(planet))
prins = Human("Prins")
planet.add(prins)
print(repr(planet))
print(planet)
[ oop/universe.py ]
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
# create a new planet
planet = Planet()
# populate with random humans and robots
for index in range(random.randint(1, 10)):
robot = Robot(f"Robot{index}")
planet.add(robot)
for index in range(random.randint(1, 10)):
human = Human(f"Human{index}")
planet.add(human)
# add to list of planets
self.planets.append(planet)
def show_populations(self):
num_subplots = len(self.planets)
fig = plt.figure()
for index in range(num_subplots):
planet = self.planets[index]
num_humans = 0
num_robots = 0
for inhabitant in planet.inhabitants:
if isinstance(inhabitant, Human):
num_humans += 1
elif isinstance(inhabitant, Robot):
num_robots += 1
ax = fig.add_subplot(1, num_subplots, index+1)
ax.bar([1, 2], [num_humans, num_robots])
plt.tight_layout()
plt.show()
if (__name__ == "__main__"):
universe = Universe()
universe.generate()
universe.generate()
universe.show_populations()
[ oop/tech.py ]
from abc import ABC, abstractmethod
class Tech(ABC):
@abstractmethod
def activate():
pass
@abstractmethod
def deactivate():
pass
[ oop/laser.py ]
from tech import Tech
class Laser(Tech):
MAX_RANGE = 100
def __init__(self):
super().__init__()
def __repr__(self):
return "laser()"
def activate():
print("Laser has been activated.")
def deactivate():
print("Laser has been deactivated.")
def fire(range_distance):
if (range_distance > Laser.MAX_RANGE):
print(f"Fired maximum range of {Laser.MAX_RANGE}")
else:
print(f"Fired a distance of {range_distance}")
if __name__ == "__main__":
laser = Laser()
print(repr(laser))
[ oop/jetpack.py ]
from tech import Tech
class JetPack(Tech):
def __init__(self):
super().__init__()
def __repr__(self):
return "jetpack()"
def activate():
print("Jetpack has been activated.")
def deactivate():
print("Jetpack has been deactivated.")
if __name__ == "__main__":
jetpack = JetPack()
print(repr(jetpack))
[ oop/clothing.py ]
class Clothing:
def __init__(self, colour, material):
self.colour = colour
self.material = material
if __name__ == "__main__":
red_silk = Clothing("Red", "Silk")
Copyright © 2023 Prins Butt, All rights reserved.