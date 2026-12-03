trees = set()

inp = open("input.txt").read().splitlines()
for r, row in enumerate(inp):
    for c, ch in enumerate(row):
        if ch == '#':
            trees.add((r, c))
sorted_trees = sorted(trees)
N = len(sorted_trees)
count2 = 0
for i, tl in enumerate(sorted_trees):
    for j in range(i + 1, N):
        tr = sorted_trees[j]
        dr, dc = tr[0] - tl[0], tr[1] - tl[1]
        br = (tr[0] + dc, tr[1] - dr)
        bl = (tl[0] + dc, tl[1] - dr)
        if br in trees and bl in trees:
            count2 += 1
print(count2 // 2)