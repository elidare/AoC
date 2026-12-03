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
                if len(trees_in_row):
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
