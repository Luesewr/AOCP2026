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
# decided_coordinates = ((11, 20), (10, 22), (12, 20))
decided_coordinates = ((47, 30), (29, 59), (56, 35))

while len(decided_variables) < len(light_connections):
    recently_updated = set()

    updated_relations = False

    for x in range(edge_size):
        for y in range(edge_size):
            overlap = grid[y][x].intersection(range(1, 4))

            for c_id_1 in overlap:
                c_x_1, c_y_1 = decided_coordinates[c_id_1 - 1]
                for c_id_2, (c_x_2, c_y_2) in enumerate(decided_coordinates, 1):
                    if c_id_1 == c_id_2:
                        continue

                    dx = c_x_2 - c_x_1
                    dy = c_y_2 - c_y_1

                    check_x = x + dx
                    check_y = y + dy

                    if check_x < 0 or check_x >= edge_size or check_y < 0 or check_y >= edge_size or c_id_2 not in grid[check_y][check_x]:
                        grid[y][x].remove(c_id_1)
                        recently_updated.add((x, y))
                        updated_relations = True
                        break
                else:
                    continue
                break

    updated_appearance = False

    appearance_count = defaultdict(int)
    appearances = defaultdict(list)
    for x in range(edge_size):
        for y in range(edge_size):
            for light_id in grid[y][x]:
                appearance_count[light_id] += 1
                appearances[light_id].append((x, y))

    decided_counts = [light_id for light_id, count in appearance_count.items() if count == 1]

    for light_id in decided_counts:
        x, y = appearances[light_id][0]

        if len(grid[y][x]) == 1:
            continue

        decided_variables.add(light_id)
        grid[y][x].intersection_update({light_id})
        recently_updated.add((x, y))
        updated_appearance = True

    if not updated_relations and not updated_appearance:
        smallest_choice = len(light_connections)

        force_update_location = None

        for x in range(edge_size):
            for y in range(edge_size):
                if len(grid[y][x].intersection({1, 2, 3})) > 0:
                    continue

                choice_size = len(grid[y][x])

                if choice_size > 1 and choice_size < smallest_choice:
                    force_update_location = (x, y)
                    smallest_choice = choice_size

        if force_update_location is not None:
            force_x, force_y = force_update_location
            print(grid[force_y][force_x])
            forced_value = list(grid[force_y][force_x])[3]
            grid[force_y][force_x] = {forced_value}
            recently_updated.add((force_x, force_y))

            decided_variables.add(corners[0])
        else:
            print('warning')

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

real_one_coordinate = (-1, -1)
searched_coordinate = (-1, -1)

for x in range(edge_size):
    for y in range(edge_size):
        if list(grid[y][x])[0] == 2026:
            searched_coordinate = (x, y)
        if list(grid[y][x])[0] == 1:
            real_one_coordinate = (x, y)

ro_x, ro_y = real_one_coordinate
sc_x, sc_y = searched_coordinate

dx = sc_x - ro_x
dy = sc_y - ro_y

print(str(decided_coordinates[0][0] + dx) + ',' + str(decided_coordinates[0][1] + dy))

