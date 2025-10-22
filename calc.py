import pandas as pd
import matplotlib.pyplot as plt
import random

class Point:
    def __init__(self):
        self.x = random.uniform(0, 1)
        self.y = random.uniform(0, 1)

    def distance_zero(self):
        return (self.x**2 + self.y**2)**0.5

class Calc:
    def __init__(self):
        self.data_list = []

    def do_calc(self):
        num_points = 1000000
        points_in_circle = 0

        for i in range(num_points):
            pt = Point()
            
            color = 'black' if pt.distance_zero() <= 1 else 'blue'
            if (color == 'black'):
                points_in_circle += 1
            
            self.data_list.append({'x': pt.x, 'y': pt.y, 'color': color})

        result = (4 * points_in_circle) / num_points

        dt = pd.DataFrame(self.data_list)

        dt.plot.scatter(x='x', y='y', c='color', s=1)
        
        plt.gca().set_aspect('equal', adjustable='box')
        plt.title(f'Monte Carlo Simulation of Pi: {result}')

        plt.plot([], [], 'o', color='black', label='Inside Circle')
        plt.plot([], [], 'o', color='blue', label='Outside Circle')
        plt.legend(loc='lower right')
        
        plt.show()

        return result