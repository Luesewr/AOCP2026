from collections import defaultdict
from math import sqrt, ceil

with open('inputs/day06.txt') as f:
    lines = f.read().strip().split('\n')

light_connections: defaultdict[int, list[int]] = defaultdict(list)

for line in lines:
    source_id_str, target_ids_str = line.split('-')
    source_id = int(source_id_str)
    target_ids = list(map(int, target_ids_str.split(',')))

    light_connections[source_id].extend(target_ids)

    for target_id in target_ids:
        light_connections[target_id].append(source_id)

corners = [source_id for source_id, target_ids in light_connections.items() if len(target_ids) == 2]
edges = [source_id for source_id, target_ids in light_connections.items() if len(target_ids) == 3]
midfield = [source_id for source_id, target_ids in light_connections.items() if len(target_ids) == 4]

edge_size = ceil(sqrt(len(light_connections)))

grid: list[list[set[int]]] = [[set() for _ in range(edge_size)] for _ in range(edge_size)]

for x in range(edge_size):
    for y in range(edge_size):
        if (x in (0, edge_size - 1)) and (y in (0, edge_size - 1)):
            grid[y][x] = set(corners)
        elif (x in (0, edge_size - 1)) or (y in (0, edge_size - 1)):
            grid[y][x] = set(edges)
        else:
            grid[y][x] = set(midfield)

decided_variables = set()

while len(decided_variables) < len(light_connections):
    for x in range(edge_size):
        for y in range(edge_size):
            if len(grid[y][x]) > 1:
                force_update_location = (x, y)
                break
        else:
            continue

        break

    force_x, force_y = force_update_location
    forced_value = list(grid[force_y][force_x])[0]
    grid[force_y][force_x] = {forced_value}
    recently_updated = {(force_x, force_y)}

    decided_variables.add(corners[0])

    while len(recently_updated) > 0:
        x, y = recently_updated.pop()
        location_ids = grid[y][x]

        location_connections = set()

        for location_id in location_ids:
            location_connections.update(light_connections[location_id])

        for dx, dy in (0, 1), (0, -1), (1, 0), (-1, 0):
            new_x = x + dx
            new_y = y + dy

            if new_x < 0 or new_x >= edge_size or new_y < 0 or new_y >= edge_size:
                continue

            new_location = grid[new_y][new_x]

            old_set = new_location.copy()

            new_location.intersection_update(location_connections)

            if old_set != new_location:
                recently_updated.add((new_x, new_y))

            if len(new_location) == 1:
                decided_variable = list(new_location)[0]
                decided_variables.add(decided_variable)

                for x_2 in range(edge_size):
                    for y_2 in range(edge_size):
                        if x_2 == new_x and y_2 == new_y:
                            continue

                        if decided_variable in grid[y_2][x_2]:
                            grid[y_2][x_2].remove(decided_variable)
                            recently_updated.add((x_2, y_2))

middle = (edge_size - 1) // 2
print(grid[middle][middle])
