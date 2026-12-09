DAMAGED = '.'
OBSTRUCTION = '#'
VERTICAL = '|'
HORIZONTAL = '-'
TOP_LEFT = 'F'
TOP_RIGHT = '7'
BOTTOM_LEFT = 'L'
BOTTOM_RIGHT = 'J'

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

}

with (open('9.txt', 'r') as f):
    layout = [list(l.strip()) for l in f.readlines()]

    layout_height = len(layout)
    layout_width = len(layout[0])

    # First, angles
    if layout[0][0] == DAMAGED:
        layout[0][0] = TOP_LEFT
    if layout[layout_height - 1][0] == DAMAGED:
        layout[layout_height - 1][0] = BOTTOM_LEFT
    if layout[0][layout_width - 1] == DAMAGED:
        layout[0][layout_width - 1] = TOP_RIGHT
    if layout[layout_height - 1][layout_width - 1] == DAMAGED:
        layout[layout_height - 1][layout_width - 1] = BOTTOM_RIGHT

    print(lefts)

    # while changed:
    changed = False
    for i in range(layout_height):
        for j in range(layout_width):
            # Nope. Just get the surrounding figures, they must be 2 or more on edges or 3 or more inside
            if i == 0 and 0 < j < layout_width - 1:  # Top row
                left = layout[i][j - 1]
                right = layout[i][j + 1]
                down = layout[i + 1][j]
                print([left, right, down])
                if [left, down, right].count(DAMAGED) < 2:
                    possible_trace = lefts[left] & rights[right] & downs[down]
                    print(lefts[left], rights[right], downs[down])
                    print(possible_trace)  # If intersection of possible is only one trace, it is the new value
                    if len(possible_trace) == 1:
                        layout[i][j] = list(possible_trace)[0]
                        changed = True

            # Todo sides and last row
            # Todo insides with 'ups'

    # Print layout
    for i in range(layout_height):
        print(''.join(layout[i]))
