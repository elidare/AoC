DAMAGED = '.'
OBSTRUCTION = '#'
VERTICAL = '|'
HORIZONTAL = '-'
TOP_LEFT = 'F'
TOP_RIGHT = '7'
BOTTOM_LEFT = 'L'
BOTTOM_RIGHT = 'J'

PRINTING_RULES = {
    VERTICAL: 2,
    HORIZONTAL: 3,
    TOP_LEFT: 5,
    TOP_RIGHT: 7,
    BOTTOM_LEFT: 11,
    BOTTOM_RIGHT: 13
}

# If e.g. DAMAGED is left to the cell, the cell can be any of it
lefts = {
    DAMAGED: {OBSTRUCTION, VERTICAL, HORIZONTAL, TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT},
    OBSTRUCTION: {VERTICAL, TOP_LEFT, BOTTOM_LEFT},
    VERTICAL: {VERTICAL, TOP_LEFT, BOTTOM_LEFT}, HORIZONTAL: {HORIZONTAL, TOP_RIGHT, BOTTOM_RIGHT},
    TOP_LEFT: {HORIZONTAL, TOP_RIGHT, BOTTOM_RIGHT}, TOP_RIGHT: {VERTICAL, TOP_LEFT, BOTTOM_LEFT},
    BOTTOM_LEFT: {HORIZONTAL, TOP_RIGHT, BOTTOM_RIGHT}, BOTTOM_RIGHT: {VERTICAL, TOP_LEFT, BOTTOM_LEFT}
}

rights = {
    DAMAGED: {OBSTRUCTION, VERTICAL, HORIZONTAL, TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT},
    OBSTRUCTION: {VERTICAL, TOP_RIGHT, BOTTOM_RIGHT},
    VERTICAL: {VERTICAL, TOP_RIGHT, BOTTOM_RIGHT}, HORIZONTAL: {HORIZONTAL, TOP_LEFT, BOTTOM_LEFT},
    TOP_LEFT: {VERTICAL, TOP_RIGHT, BOTTOM_RIGHT}, TOP_RIGHT: {HORIZONTAL, TOP_LEFT, BOTTOM_LEFT},
    BOTTOM_LEFT: {VERTICAL, TOP_RIGHT, BOTTOM_RIGHT}, BOTTOM_RIGHT: {HORIZONTAL, TOP_LEFT, BOTTOM_LEFT}
}

downs = {
    DAMAGED: {OBSTRUCTION, VERTICAL, HORIZONTAL, TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT},
    OBSTRUCTION: {HORIZONTAL, BOTTOM_LEFT, BOTTOM_RIGHT},
    VERTICAL: {VERTICAL, TOP_RIGHT, TOP_LEFT}, HORIZONTAL: {HORIZONTAL, BOTTOM_RIGHT, BOTTOM_LEFT},
    TOP_LEFT: {HORIZONTAL, BOTTOM_LEFT, BOTTOM_RIGHT}, TOP_RIGHT: {HORIZONTAL, BOTTOM_LEFT, BOTTOM_RIGHT},
    BOTTOM_LEFT: {VERTICAL, TOP_RIGHT, TOP_LEFT}, BOTTOM_RIGHT: {VERTICAL, TOP_RIGHT, TOP_LEFT}
}

ups = {
    DAMAGED: {OBSTRUCTION, VERTICAL, HORIZONTAL, TOP_LEFT, TOP_RIGHT, BOTTOM_LEFT, BOTTOM_RIGHT},
    OBSTRUCTION: {HORIZONTAL, TOP_RIGHT, TOP_LEFT},
    VERTICAL: {VERTICAL, BOTTOM_LEFT, BOTTOM_RIGHT}, HORIZONTAL: {HORIZONTAL, TOP_LEFT, TOP_RIGHT},
    TOP_LEFT: {VERTICAL, BOTTOM_LEFT, BOTTOM_RIGHT}, TOP_RIGHT: {VERTICAL, BOTTOM_LEFT, BOTTOM_RIGHT},
    BOTTOM_LEFT: {HORIZONTAL, TOP_RIGHT, TOP_LEFT}, BOTTOM_RIGHT: {HORIZONTAL, TOP_RIGHT, TOP_LEFT}
}

with (open('9.txt', 'r') as f):
    layout = [list(l.strip()) for l in f.readlines()]

    layout_height = len(layout)
    layout_width = len(layout[0])

    # First, put angles
    if layout[0][0] == DAMAGED:
        layout[0][0] = TOP_LEFT
    if layout[layout_height - 1][0] == DAMAGED:
        layout[layout_height - 1][0] = BOTTOM_LEFT
    if layout[0][layout_width - 1] == DAMAGED:
        layout[0][layout_width - 1] = TOP_RIGHT
    if layout[layout_height - 1][layout_width - 1] == DAMAGED:
        layout[layout_height - 1][layout_width - 1] = BOTTOM_RIGHT

    while True:
        changed = False
        for i in range(layout_height):
            for j in range(layout_width):
                if layout[i][j] != DAMAGED:
                    continue

                # For simplicity, we pretend the row [i - 1] and [layout_height] consist of ---
                # And columns [j - 1] and [layout_width] consist of |
                # Get the surrounding figures. If there are less than 3 damaged, try to figure out
                # Top row
                up = HORIZONTAL if i == 0 and 0 < j < layout_width - 1 else layout[i - 1][j]
                # Bottom row
                down = HORIZONTAL if i == layout_height - 1 and 0 < j < layout_width - 1 else layout[i + 1][j]
                # Left column
                left = VERTICAL if j == 0 and 0 < i < layout_height - 1 else layout[i][j - 1]
                # Right column
                right = VERTICAL if j == layout_width - 1 and 0 < i < layout_height - 1 else layout[i][j + 1]

                if [up, left, down, right].count(DAMAGED) < 3:
                    possible_trace = lefts[left] & ups[up] & downs[down] & rights[right]
                    # If intersection of possible is only one trace, it is the new value
                    if len(possible_trace) == 1:
                        layout[i][j] = list(possible_trace)[0]
                        changed = True

        # If we did not change anything in the last cycle, then there is nothing more to change
        if not changed:
            break

    # Print layout to check it
    for i in range(layout_height):
        print(''.join(layout[i]))

    printing_time = 0
    for i in range(layout_height):
        for j in range(layout_width):
            if layout[i][j] in PRINTING_RULES.keys():
                printing_time += (1 + i + 1000 * j) * PRINTING_RULES[layout[i][j]]

    print('Part 1:', printing_time)
