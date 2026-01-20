import sys
import math

# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.

# w: width of the building.
# h: height of the building.
w, h = [int(i) for i in input().split()]
n = int(input())  # maximum number of turns before game over.
x0, y0 = [int(i) for i in input().split()]

# game loop
min_x = 0
min_y = 0

while True:
    bomb_dir = input()  # the direction of the bombs from batman's current location (U, UR, R, DR, D, DL, L or UL)

    if "U" in bomb_dir:
        h = y0 - 1
    elif "D" in bomb_dir:
        min_y = y0 + 1

    if "R" in bomb_dir:
        min_x = x0 + 1
    if "L" in bomb_dir:
        w = x0 - 1

    print(w, h, file=sys.stderr, flush=True)
    print(min_x, min_y, file=sys.stderr, flush=True)

    y0 = (min_y + h) // 2
    x0 = (min_x + w) // 2

    print(x0, y0)
    # Write an action using print
    # To debug: print("Debug messages...", file=sys.stderr, flush=True)



    # the location of the next window Batman should jump to.
fac