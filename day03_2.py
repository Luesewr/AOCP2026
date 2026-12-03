with open('inputs/day03.txt') as f:
    lines = [line.strip() for line in f.readlines()]

trees = []

for y in range(len(lines)):
    for x in range(len(lines[y])):
        if lines[y][x] == '#':
            trees.append((x, y))

tree_set = set(trees)

square_count = 0

for tree_index_1, tree_1 in enumerate(trees):
    for tree_index_2, tree_2 in enumerate(trees[tree_index_1 + 1:]):
        tx_1, ty_1 = tree_1
        tx_2, ty_2 = tree_2

        d_x = tx_2 - tx_1
        d_y = ty_2 - ty_1

        tree_3 = (tx_1 - d_y, ty_1 + d_x)
        tree_4 = (tx_2 - d_y, ty_2 + d_x)

        if tree_3 in tree_set and tree_4 in tree_set:
            square_count += 1

print(square_count // 2)
