TREE = '#'
squares = 0

with open('3.txt', 'r') as f:
    layout = [l.strip() for l in f.readlines()]

    layout_height = len(layout)
    layout_width = len(layout[0])

    for i in range(layout_height):
        trees_in_row = []  # Save the x-coord of the trees in this row

        for j in range(layout_width):
            if layout[i][j] == TREE:
                # For each tree that we saved, count the distance between them and check,
                # if there are trees in i + distance row
                for m in trees_in_row:
                    distance = j - m
                    # Check trees below and if there are trees, add up a square
                    if i + distance >= layout_height:
                        continue

                    if layout[i + distance][m] == TREE and layout[i + distance][j] == TREE:
                        squares += 1
                            
                trees_in_row.append(j)  # If found a tree, save its x-coord

    print('Part 1:', squares)

    trees_in_layout = []  # For part 2, save all the trees coords

    for i in range(layout_height):
        for j in range(layout_width):
            if layout[i][j] == TREE:
                for upper_corner_y, upper_corner_x in trees_in_layout:
                    # We treat tree at (upper_corner_y, upper_corner_x) as an upper corner
                    # Let's treat current (i, j) as the possible left corner of a rotated square, its j < upper_corner_x
                    if j >= upper_corner_x:
                        continue
                    # Count the distance between trees
                    vertical_dist, horizontal_dist = i - upper_corner_y, upper_corner_x - j
                    # Now if a right corner of this square is not a tree
                    # (distances are switched and added to the upper corner), then it's not a square
                    right_corner_y, right_corner_x = upper_corner_y + horizontal_dist, upper_corner_x + vertical_dist
                    if right_corner_y >= layout_height or right_corner_x >= layout_width:
                        continue
                    if layout[right_corner_y][right_corner_x] != TREE:
                        continue
                    # But if it is indeed a tree, we need to check the lower corner to also be a tree
                    # Calculate the distances from the right corner
                    if right_corner_y + vertical_dist >= layout_height or right_corner_x - horizontal_dist < 0:
                        continue

                    if layout[right_corner_y + vertical_dist][right_corner_x - horizontal_dist] == TREE:
                        # We add up to the Part 1 squares
                        squares += 1

                trees_in_layout.append((i, j))

    print('Part 2:', squares)
