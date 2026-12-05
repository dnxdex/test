from human_class import Human
from robot_class import Robot


class Planet:

    def __init__(self, name="earth"):
        self.inhabitants = {'humans': [], 'robots': []}
        self.name = name

    def add_human(self, human):
        new_human = Human()
        self.inhabitants['humans'].append(new_human)

    def remove_human(self, human):
        if human in self.inhabitants["humans"]:
            self.inhabitants["humans"].remove(human)

    def add_robot(self, robot):
        new_robot = Robot()
        self.inhabitants["robots"].append(new_robot)

    def remove_robot(self, robot):
        if robot in self.inhabitants["robots"]:
            self.inhabitants["robots"].remove(robot)

    def __repr__(self):
        return f"planet = {self.name} humans = {self.inhabitants['humans']} robots = {self.inhabitants['robots']}"

    def __str__(self):
        return (f"planet name is {self.name} and the humans are = {self.inhabitants["humans"]} with robots ="
                f"{self.inhabitants["robots"]}")
