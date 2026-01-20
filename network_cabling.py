import sys
import math

# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.

n = int(input())
min_x, max_x = None, None
y_values = []
y_length = 0

for i in range(n):
    x, y = [int(j) for j in input().split()]
    print(x, y, file=sys.stderr, flush=True)
    y_values.append(y)
    if max_x is None or x > max_x:
        max_x = x
    if min_x is None or x < min_x:
        min_x = x

x_length = max_x - min_x
sorted_y = sorted(y_values)
median = sorted_y[n//2]

for i in range(n):
    y_length += abs(y_values[i] - median) 

print(x_length + y_length)

# print(sum, file=sys.stderr, flush=True)

# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)