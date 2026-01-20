import sys
import math

# Don't let the machines win. You are humanity's last hope...

width = int(input())  # the number of cells on the X axis
height = int(input())  # the number of cells on the Y axis
cell = []

for i in range(height):
    line = input()  # width characters, each either 0 or .
    cell.append(line)
    print(cell[i], file=sys.stderr, flush=True)

for y in range(height):
    for x in range(width):  
        if cell[y][x] == "0":
            x2, y2 = -1, -1
            for i in range(x+1, width):
                if cell[y][i] == "0":
                    x2, y2 = i, y
                    break
            x3, y3 = -1, -1   
            for i in range(y+1, height):
                if cell[i][x] == "0":
                    x3, y3 = x, i
                    break
            print(x, y, x2, y2, x3, y3)

            

# Write an action using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)


# Three coordinates: a node, its right neighbor, its bottom neighbor

