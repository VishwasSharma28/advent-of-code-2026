from itertools import combinations

grid = open("input.txt").read().splitlines()

trees = set()

for r, row in enumerate(grid):
    for c, cell in enumerate(row):
        if cell == '#':
            trees.add((r, c))

count = 0

for r, row in enumerate(grid):
    row_trees = [c for c, cell in enumerate(row) if cell == '#']

    for c1, c2 in combinations(row_trees, 2):
        distance = c2 - c1

        bottom_left = (r + distance, c1)
        bottom_right = (r + distance, c2)

        if bottom_left in trees and bottom_right in trees:
            count += 1

print(count)