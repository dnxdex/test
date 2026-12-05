from inhabitant import Inhabitant


class Human(Inhabitant):

    def __init__(self, name="Human", age=0):
        super.__init__(name, age)

    def displayname(self):
        return self.name

    def __str__(self):
        return f'Human {self.name} is {self.age} years old.'

    def increase_age(self):
        self.age += 1

    def increase_energy(self, amount):
        self.energy += amount
        if self.energy > 100:
            self.energy = 100

    def move(self, distance):
        if self.energy - distance > 0:
            self.energy -= distance
        else:
            self.energy = 0

    def __repr__(self):
        return self.name


### Trees

A tree is a hierarchical data structure made from nodes. The highest node is called the root and
each node stores its data and a pointer to its child nodes. Binary trees have up to 2 children nodes.
When storing data smaller data is stored to the left of the node and larger is stored to the right.
Nodes can be stored anywhere in memory

#### Advantages

Reading the data in order gives the data sorted