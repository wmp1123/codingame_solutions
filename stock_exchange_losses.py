import sys
import math

# Auto-generated code below aims at helping you parse
# the standard input according to the problem statement.
stock = []
n = int(input())

for i in input().split():
    v = int(i)
    stock.append(v)
    print(v, file=sys.stderr, flush=True)

worst = 0
highest = stock[0]

for i in range(1, n):
    drop = stock[i] - highest
    if drop < worst:
        worst = drop

    if stock[i] > highest:
        highest = stock[i]

print(worst) 
        
# Write an answer using print
# To debug: print("Debug messages...", file=sys.stderr, flush=True)