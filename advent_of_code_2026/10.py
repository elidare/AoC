PATH = '.'
CRYSTAL = '#'
ROBOT = '@'
SHELTER = 'S'
# I see that a robot always start at position (1, 1) of a split.
# Let's hardcode it.
ROBOT_COORDS = (1, 1)


def find_shortest_path(split_):
    # split_ is a subregion with one shelter
    queue = [[ROBOT_COORDS]]  # consists of a possible paths
    min_path_length = 1_000_000
    visited = {ROBOT_COORDS}

    while queue:
        path = queue.pop(0)
        last_tile = path[-1]

        for dy, dx in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
            neighbour_tile_y, neighbour_tile_x = last_tile[0] + dy, last_tile[1] + dx
            tile = split_[neighbour_tile_y][neighbour_tile_x]
            if tile == PATH and (neighbour_tile_y, neighbour_tile_x) not in visited:
                visited.add((neighbour_tile_y, neighbour_tile_x))
                new_path = path[:]
                new_path.append((neighbour_tile_y, neighbour_tile_x))
                queue.append(new_path)
            if tile == SHELTER:
                min_path_length = min(min_path_length, len(path))

    return min_path_length


with open('10.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines()]
    lines.append('')  # Just a hack to add the last region to the following list
    regions = []
    regions_split = []  # A list of regions that are split by the walls with 1 shelter in each split
    # region_isolated_shelters_number has a list of shelter numbers for each region, e.g. [3, 4, 3] for the example
    region_isolated_shelters_number = []
    current_region = []

    # Data preparation
    for line in lines:
        if line:
            current_region.append(line)
            shelters_num = line.count(SHELTER)
            if shelters_num:
                region_isolated_shelters_number.append(shelters_num)
        else:
            regions.append(current_region)
            current_region = []

    # Splitting the regions to single-shelter ones, e.g.
    # one split is
    # #######
    # #@#...#
    # #.#.#.#
    # #...#.#
    # #.#####
    # #....S#
    # #######
    for i in range(len(regions)):
        region = regions[i]
        offset = len(region[0]) // region_isolated_shelters_number[i]
        current_region = []
        for j in range(region_isolated_shelters_number[i]):
            current_region_split = []
            for k in range(len(region)):
                line = region[k]
                line_split = line[j * offset:(j + 1) * offset + 1]
                # I want to replace a robot tile with a path, so it is easier to find a path
                if k == ROBOT_COORDS[0]:
                    line_split = line_split[:ROBOT_COORDS[1]] + PATH + line_split[ROBOT_COORDS[1] + 1:]
                current_region_split.append(list(line_split))
            current_region.append(current_region_split)
        regions_split.append(current_region)

    regions_multiply = 1
    for r in regions_split:
        split_sum = 0
        for split in r:
            split_sum += find_shortest_path(split)
        regions_multiply *= split_sum

    print('Part 1:', regions_multiply)

    # For Part 2, might have not a coordinate path, but a DRLU commands, and every robot position at a moment
    # If at least one robot can move, add this instruction to a queue. Also there is no visited, because they can move around
