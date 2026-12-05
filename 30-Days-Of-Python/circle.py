# This calculates areas and circumferences of circles

import matplotlib.patches as patches
import matplotlib.pyplot as plt
import math
from decimal import Decimal

RED = "\033[91m"
RESET = "\033[0m"

print("")
print('='*50)
print(f"{'Circle Calculator':^50}")
print('='*50)
print("")

loop = True

while (loop):
    print('-'*50)
    radius = Decimal(input("Radius: "))
    p = Decimal(str(math.pi))
    circumference = round(2 * radius * p, 2)
    area =  round(radius ** 2 * p, 2)
    print(f"Circumference: {circumference}")
    print(f"Area: {area}")
    print('-'*50)

    fig, ax = plt.subplots()
    circle = patches.Circle(
        (radius, radius),
        radius=radius,
        edgecolor='orange',
        facecolor='lightblue',
        linewidth=3
    )

    ax.text(
        radius + (radius/2), radius,
        f'Radius: {radius}',
        ha='center',
        va='center',
        fontsize=12,
        color='black',
        weight='bold'
    )

    ax.text(
        2 * radius + (radius*1/5), 2 * radius + (radius*1/5),
        f'Circumference: {circumference}\nArea: {area}',
        ha='right',
        va='center',
        fontsize=12,
        color='black',
        weight='bold',
        bbox=dict(facecolor="lightblue", edgecolor="black", linewidth=3)
    )


    x = [radius, radius*2]
    y = [radius, radius]
    plt.plot(x, y, marker='o', color='orange', linewidth=6, markersize=12)

    ax.add_patch(circle)
    ax.set_aspect('equal')
    ax.set_xlim(0, 2 * radius + (radius*1/5))
    ax.set_ylim(0, 2 * radius + (radius*1/5))
    plt.grid(True, linestyle='--', alpha=0.6)

    plt.show()
    loop = True if input("Continue? (y/n): ").strip().lower() == 'y' else False
    print("\033[F\033[K")