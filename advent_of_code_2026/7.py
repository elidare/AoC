SHOVEL = 'SHOVEL'


class Commands:
    AT = 'at'
    FROM = 'from'
    BETWEEN = 'between'


def find_next(node, instruction):
    if instruction[0] == Commands.AT:
        return instruction[1]
    if instruction[0] == Commands.FROM:
        next_node = find_next(instruction[1], instructions[instruction[1]])
        return [next_node[0] + instruction[2][0], next_node[1] + instruction[2][1]]
    if instruction[0] == Commands.BETWEEN:
        next_node_a = find_next(instruction[1], instructions[instruction[1]])
        next_node_b = find_next(instruction[2], instructions[instruction[2]])
        diff_y, diff_x = (next_node_b[0] - next_node_a[0]) // 2, (next_node_b[1] - next_node_a[1]) // 2
        return [next_node_a[0] + diff_y, next_node_a[1] + diff_x]


with open('7.txt', 'r') as f:
    # {'A': ['at', [10606,13707]], 'B': ['from', 'A', [+17,-161]], 'SHOVEL': ['between', 'F', 'C'], etc}
    instructions = dict()
    count = 0
    while True:
        line = f.readline().strip()

        if not line:
            break
        count += 1
        line_split = [l.strip() for l in line.split('is')]  # Because I don't want to split by ' is '
        command = line_split[1].split()
        if line_split[0] in instructions:
            print('WTF', line_split, instructions[line_split[0]])
            # Todo add mapping if we have the same instruction

        if Commands.AT in command:
            instructions[line_split[0]] = [Commands.AT, [int(n) for n in command[1].split(',')]]
        elif Commands.FROM in command:
            instructions[line_split[0]] = [Commands.FROM, command[2], [int(n) for n in command[0].split(',')]]
            # Todo add the other way around command
        elif Commands.BETWEEN in command:
            instructions[line_split[0]] = [Commands.BETWEEN, command[1], command[3]]

    # print('Part 1:', find_next(SHOVEL, instructions[SHOVEL]))

    print(count, len(instructions.values()))
    print(len(instructions.keys()))
    # Requires some mappings
