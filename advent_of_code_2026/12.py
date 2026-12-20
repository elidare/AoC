import copy


# https://www.reddit.com/r/adventofcode/s/WzcHu6pEEi

RECURSIVE = 'recursive'
MUNDANE = 'mundane'
WALL = '#'
PATH = '.'
STEPS = 3  # 8
START_ROOM = 'T'


with open('12.txt', 'r') as f:
    lines = [line.strip() for line in f.readlines()]
    lines.append('')  # Just a hack to add the last region to the following list
    rooms = dict()

    for line in lines:
        if line.startswith('Room'):
            room_name = line.split('"')[1]
            rooms[room_name] = {MUNDANE: [], RECURSIVE: []}
        elif not line:
            continue
        elif line.count(PATH) > 0:
            rooms[room_name][MUNDANE].append(line)
        else:
            rooms[room_name][RECURSIVE].append(line)

    room_size = len(rooms[START_ROOM][RECURSIVE])

    room_name = START_ROOM
    current_rooms = rooms[room_name][RECURSIVE]
    # print(current_rooms)
    print('================================ STEP 1')
    # if _ != 0:
    #     current_rooms = copy.deepcopy(expanded_rooms)
    expanded_rooms = []
    room_name = ''  #
    for row in current_rooms:
        expanded_rows = ['' for _ in range(room_size)]
        # print(expanded_rows)
        for room in row:
            for i in range(len(expanded_rows)):
                expanded_rows[i] += rooms[room][RECURSIVE][i]
        # print(expanded_rows)

        expanded_rooms += expanded_rows
    # print(expanded_rooms)

    current_rooms = expanded_rooms[:]
    print('================================ STEP 2')
    expanded_rooms = []
    room_name = ''  #
    for row in current_rooms:
        expanded_rows = ['' for _ in range(room_size)]
        # print(expanded_rows)
        for room in row:
            for i in range(len(expanded_rows)):
                expanded_rows[i] += rooms[room][RECURSIVE][i]
        # print(expanded_rows)

        expanded_rooms += expanded_rows
    # print(len(expanded_rooms), expanded_rooms)

    current_rooms = expanded_rooms[:]
    print('================================ STEP 3')
    expanded_rooms = []
    room_name = ''  #
    for row in current_rooms:
        expanded_rows = ['' for _ in range(room_size)]
        # print(expanded_rows)
        for room in row:
            for i in range(len(expanded_rows)):
                expanded_rows[i] += rooms[room][RECURSIVE][i]
        # print(expanded_rows)

        expanded_rooms += expanded_rows
    # print(len(expanded_rooms), len(expanded_rooms[0]))

    print('================================ STEP 4')
    current_rooms = expanded_rooms[:]
    expanded_rooms = []
    room_name = ''  #
    for row in current_rooms:
        expanded_rows = ['' for _ in range(room_size)]
        # print(expanded_rows)
        for room in row:
            for i in range(len(expanded_rows)):
                expanded_rows[i] += rooms[room][RECURSIVE][i]
        # print(expanded_rows)

        expanded_rooms += expanded_rows
    print(expanded_rooms)

    # print('================================ STEP 5')
    # current_rooms = expanded_rooms[:]
    # expanded_rooms = []
    # room_name = ''  #
    # for row in current_rooms:
    #     expanded_rows = ['' for _ in range(room_size)]
    #     # print(expanded_rows)
    #     for room in row:
    #         for i in range(len(expanded_rows)):
    #             expanded_rows[i] += rooms[room][RECURSIVE][i]
    #     # print(expanded_rows)
    #
    #     expanded_rooms += expanded_rows
    # print(len(expanded_rooms), len(expanded_rooms[0]))



