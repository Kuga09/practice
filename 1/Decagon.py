import matplotlib.pyplot as plt
import math


class Decagon:
    def __init__(self, side):
        self.side = side
        self.angle = math.pi / 5  
        
    def inscribed_circle(self):
        R_in = self.side / (2 * math.tan(math.pi / 10))
        area = math.pi * R_in**2 
        print(f'Радиус вписанной окружности: {round(R_in, 2)}')
        print(f'Площадь вписанной окружности: {round(area, 2)}')
        
    def circumscribed_circle(self):
        R_out = self.side / (2 * math.sin(math.pi / 10))
        area = math.pi * R_out**2
        print(f'Радиус описанной окружности: {round(R_out, 2)}')
        print(f'Площадь описанной окружности: {round(area, 2)}')
        
    def decagon_info(self):
        perimeter = self.side * 10
        area = 2.5 * self.side**2 * (1 / math.tan(math.pi / 10))
        print(f'Периметр десятиугольника: {perimeter}')
        print(f'Площадь десятиугольника: {round(area, 2)}')
        
    def draw(self):
        R_out = self.side / (2 * math.sin(math.pi / 10))
        R_in = self.side / (2 * math.tan(math.pi / 10))
        
        x = [R_out * math.cos(i * self.angle) for i in range(10)]
        y = [R_out * math.sin(i * self.angle) for i in range(10)]
        
        x.append(x[0])
        y.append(y[0])
        
        fig, ax = plt.subplots(figsize=(8, 8))
        
        ax.plot(x, y, 'bo-', markersize=6, linewidth=2, label='Десятиугольник')
        ax.fill(x, y, alpha=0.3, color='lightblue')
        
        # Описанная окружность
        circle_out = plt.Circle((0, 0), R_out, color='red', fill=False, 
                               linestyle='--', linewidth=2, label='Описанная окружность')
        ax.add_patch(circle_out)
        
        # Вписанная окружность
        circle_in = plt.Circle((0, 0), R_in, color='green', fill=False, 
                              linestyle='--', linewidth=2, label='Вписанная окружность')
        ax.add_patch(circle_in)
        
        ax.axhline(0, color='black', linewidth=0.5)
        ax.axvline(0, color='black', linewidth=0.5)
        ax.grid(True, linestyle=':', alpha=0.7)
        ax.set_aspect('equal')
        ax.legend()
        
        limit = R_out + 1
        plt.xlim(-limit, limit)
        plt.ylim(-limit, limit)
        plt.title('Правильный десятиугольник', fontsize=14)
        plt.show()