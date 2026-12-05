# This calculates Euclidean distances

import matplotlib.pyplot as plt

RED = "\033[91m"
RESET = "\033[0m"

print("")
print('='*50)
print(f"{'Euclidean Distance Calculator':^50}")
print('='*50)
print("")
loop = True

def clear_lines(n):
  for _ in range(n):
    print("\033[1A\033[2K", end="")

while (loop):
    print('-'*50)
    x_a = int(input("Enter x for Point A: "))
    y_a = int(input("Enter y for Point A: "))
    x_b = int(input("Enter x for Point B: "))
    y_b = int(input("Enter y for Point B: "))
    ed = round(((x_a - x_b)**2 + (y_a - y_b)**2) ** 0.5, 2)
    clear_lines(4)
    print(f"{f'A: ({x_a}, {y_a})':^50}")
    print(f"{f'B: ({x_b}, {y_b})':^50}")
    ansi_len = len(RED) + len(RESET)

    print(f"{f'Distance: {RED}{ed}{RESET}':^{50 + ansi_len}}")
    print('-'*50)
    x = [x_a, x_b]
    y = [y_a, y_b]

    plt.plot(x, y, marker='o', color='orange')
    plt.text((x_a + x_b)/2, ((y_a + y_b)/2), f"Distance: {ed}", ha='center', va='bottom', color='blue', bbox=dict(facecolor='white', boxstyle='round,pad=0.3'))
    plt.title("Line Plot")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.show()
    loop = True if input("Continue? (y/n): ").strip().lower() == 'y' else False
    print("\033[F\033[K")
    