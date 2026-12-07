# Part 1: needed the inspiration from Reddit because I not know maths
# https://www.reddit.com/r/adventofcode/s/hFswPFD6oS
# The code is written by me, I only took the distance idea

# Part 2: still having the same reddit idea of getting shortest distances between 1 and 2026, 2 and 2026, and 3 and 2026
# Can't solve. Give up for now.

# And it's a tree! I love trees (not)
def find_diagonal(corner):
    queue = [[corner]]  # Randomly first angle
    diag = set()  # All the light that have 'distance' from the corner
    visited = {corner}

    while queue:
        connections = queue.pop(0)
        last_light = connections[-1]
        if len(connections) - 1 == distance:  # Subtract the corner as the starting point
            diag.add(last_light)

        for l_id in updated_lights[last_light]:
            if l_id not in visited:
                queue.append(connections + [l_id])

            visited.add(l_id)

    return diag


def find_distance(light_id):
    queue = [[light_id]]
    visited = {light_id}
    min_distance = 1_000_000

    while queue:
        connections = queue.pop(0)
        last_light = connections[-1]

        if len(connections) >= min_distance:
            break

        for l_id in updated_lights[last_light]:
            if l_id == 2026:
                print('Connections: ', connections)
                min_distance = min(min_distance, len(connections))
                continue

            if l_id not in visited:
                queue.append(connections + [l_id])

            visited.add(l_id)

    return min_distance


with open('6.txt', 'r') as f:
    # {7: [8], 6: [9, 8], 1: [4, 6], 5: [7, 6, 2], 9: [2, 4], 3: [1], 8: [3]}
    lights = {int(line.strip().split('-')[0]):
              [int(v) for v in line.strip().split('-')[1].split(',')]
              for line in f.readlines()}

    # Let's update the list to get all the connections
    updated_lights = {}
    for k, v in lights.items():
        for light_id in v:
            if updated_lights.get(k):
                updated_lights[k].update(lights[k])
            else:
                updated_lights[k] = set(lights[k])

            if updated_lights.get(light_id):
                updated_lights[light_id].add(k)
            else:
                updated_lights[light_id] = {k}

            if lights.get(light_id):
                updated_lights[light_id].update(lights[light_id])

    # I calculated the number of lights in the personal input and I know it is a perfect square
    grid_size = int(len(updated_lights) ** (1/2))

    # Find the connection to only 2 (angles)
    angles = dict()
    for k, v in updated_lights.items():
        if len(v) == 2:
            angles[k] = v

    # The Manhattan distance from the corner (0, 0) to the center (grid_size // 2 + 1) is
    # center_coord = (grid_size // 2, grid_size // 2)
    # corner_coord = (0, 0)
    # distance = center_coord[0] - corner_coord[0] + center_coord[1] - corner_coord[1]

    # Find diagonals from the 2 corners
    # diagonals = list()
    # for corner in list(angles.keys())[:2]:
    #     diagonals.append(find_diagonal(corner))
    #
    # print('Part 1: ', diagonals[0].intersection(diagonals[1]))

    # Part 2:
    distances = list()
    for light_id in (1, 2, 3):
        distances.append(find_distance(light_id))
    print(distances)

    # Draft
    possible_coordinates = list()
    light_coordinates = ((47, 30), (29, 59), (56, 35))
    for k in range(len(distances)):
        l_coord = light_coordinates[k]
        distance = distances[k]
        coords = set()
        for i in range(distance):
            for (dx, dy) in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
                # print(l_coord[0] + dx * i, l_coord[1] + dy * (distance - i))  # x, y
                coords.add((l_coord[0] + dx * i, l_coord[1] + dy * (distance - i)))
        # print(k, coords)
        possible_coordinates.append(coords)

    print(possible_coordinates[0] & possible_coordinates[1] & possible_coordinates[2])
