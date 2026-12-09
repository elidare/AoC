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

NOT_TOP_ROW = {VERTICAL, BOTTOM_LEFT, BOTTOM_RIGHT}
NOT_BOTTOM_ROW = {VERTICAL, TOP_LEFT, TOP_RIGHT}
NOT_LEFT_COLUMN = {HORIZONTAL, TOP_RIGHT, BOTTOM_RIGHT}
NOT_RIGHT_COLUMN = {HORIZONTAL, TOP_LEFT, BOTTOM_LEFT}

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

                # Get the surrounding figures. If there are less than 3 damaged, try to figure out
                # Top row
                if i == 0 and 0 < j < layout_width - 1:
                    left = layout[i][j - 1]
                    right = layout[i][j + 1]
                    down = layout[i + 1][j]
                    if [left, down, right].count(DAMAGED) < 3:
                        # Exclude |, L, J because they cannot be on the 1st row
                        possible_trace = (lefts[left] & rights[right] & downs[down]).difference(NOT_TOP_ROW)
                        print(lefts[left], rights[right], downs[down])
                        print(possible_trace)  # If intersection of possible is only one trace, it is the new value
                        if len(possible_trace) == 1:
                            layout[i][j] = list(possible_trace)[0]
                            print(i, j, layout[i][j])
                            changed = True

                # Bottom row
                if i == layout_height - 1 and 0 < j < layout_width - 1:
                    left = layout[i][j - 1]
                    right = layout[i][j + 1]
                    up = layout[i - 1][j]
                    if [left, up, right].count(DAMAGED) < 3:
                        possible_trace = (rights[right] & ups[up] & lefts[left]).difference(NOT_BOTTOM_ROW)
                        print(lefts[left], ups[up], rights[right])
                        print((i, j), right, possible_trace)  # If intersection of possible is only one trace, it is the new value
                        if len(possible_trace) == 1:
                            layout[i][j] = list(possible_trace)[0]
                            # print(i, j, layout[i][j])
                            changed = True

                # Left column
                if j == 0 and 0 < i < layout_height - 1:
                    right = layout[i][j + 1]
                    up = layout[i - 1][j]
                    down = layout[i + 1][j]
                    if [up, right, down].count(DAMAGED) < 3:
                        possible_trace = (rights[right] & ups[up] & downs[down]).difference(NOT_LEFT_COLUMN)
                        # print(rights[right], ups[up], downs[down])
                        # print(possible_trace)  # If intersection of possible is only one trace, it is the new value
                        if len(possible_trace) == 1:
                            layout[i][j] = list(possible_trace)[0]
                            # print(i, j, layout[i][j])
                            changed = True

                # Right column
                if j == layout_width - 1 and 0 < i < layout_height - 1:
                    left = layout[i][j - 1]
                    up = layout[i - 1][j]
                    down = layout[i + 1][j]
                    if [up, left, down].count(DAMAGED) < 3:
                        possible_trace = (lefts[left] & ups[up] & downs[down]).difference(NOT_RIGHT_COLUMN)
                        # print(lefts[left], ups[up], downs[down])
                        # print(possible_trace)  # If intersection of possible is only one trace, it is the new value
                        if len(possible_trace) == 1:
                            layout[i][j] = list(possible_trace)[0]
                            # print(i, j, layout[i][j])
                            changed = True

                # Insides: if surrounding elements has at least 2 non-damaged, try to figure it out
                if 0 < i < layout_height - 1 and 0 < j < layout_width - 1:
                    left = layout[i][j - 1]
                    up = layout[i - 1][j]
                    down = layout[i + 1][j]
                    right = layout[i][j + 1]
                    if [up, left, down, right].count(DAMAGED) < 3:
                        possible_trace = lefts[left] & ups[up] & downs[down] & rights[right]
                        # print(lefts[left], ups[up], downs[down])
                        # print(possible_trace)  # If intersection of possible is only one trace, it is the new value
                        if len(possible_trace) == 1:
                            layout[i][j] = list(possible_trace)[0]
                            # print(i, j, layout[i][j])
                            changed = True

        # If we did not change anything in the last cycle, then there is nothing more to change
        if not changed:
            break

    print('===================================================')
    # Print layout to check it
    for i in range(layout_height):
        print(''.join(layout[i]))

    printing_time = 0
    for i in range(layout_height):
        for j in range(layout_width):
            if layout[i][j] in PRINTING_RULES.keys():
                printing_time += (1 + i + 1000 * j) * PRINTING_RULES[layout[i][j]]

    print('Part 1:', printing_time)
