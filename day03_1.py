with open('inputs/day03.txt') as f:
    lines = [line.strip() for line in f.readlines()]

line_trees = [[] for _ in range(len(lines[0]))]
column_trees = [[] for _ in range(len(lines))]

for y in range(len(lines)):
    for x in range(len(lines[y])):
        if lines[y][x] == '#':
            line_trees[y].append(x)
            column_trees[x].append(y)

square_count = 0

for line_index_1, line in enumerate(line_trees):
    for line_column_index_1, x_1 in enumerate(line):
        for line_column_index_2, x_2 in enumerate(line[line_column_index_1 + 1:]):
            column_distance = x_2 - x_1
            line_index_2 = line_index_1 + column_distance
            if line_index_2 in column_trees[x_1] and line_index_2 in column_trees[x_2]:
                square_count += 1

print(square_count)
