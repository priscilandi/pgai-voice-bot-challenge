"""
Patient model for the Pretty Good AI challenge.
"""

class Patient:
    def __init__(self, name, age, goal, background, personality, scenario_type="general", difficulty="medium"):
        self.name = name
        self.age = age
        self.goal = goal
        self.background = background
        self.personality = personality
        self.scenario_type = scenario_type
        self.difficulty = difficulty

    def introduce(self):
        return (
            f"Hi, my name is {self.name}. "
            f"I'm {self.age} years old and I'm calling because {self.goal.lower()}"
        )