import random
import math

class Point:
    def __init__(self):
        self.x = random.random()
        self.y = random.random()

    def distance_zero(self):
        x_squared = math.pow(self.x, 2)
        y_squared = math.pow(self.y, 2)
        sum = x_squared + y_squared
        return math.sqrt(sum)