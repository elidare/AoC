WAYPOINTS = 'roygbv'
furthest_instructions = WAYPOINTS[0] + WAYPOINTS[1:][::-1]  # R, then from the farthest V B G Y O


def send_robot(program):
    waypoints_index = 0
    distance = 0
    current_distance = 0

    for char in program:
        while True:
            if char == WAYPOINTS[waypoints_index]:
                # If we have two the same colors in a row, just say we add the whole round
                current_distance = len(WAYPOINTS) if current_distance == 0 else current_distance
                distance += current_distance
                current_distance = 0
                break

            current_distance += 1
            # Start over the waypoints
            waypoints_index = 0 if waypoints_index == len(WAYPOINTS) - 1 else waypoints_index + 1

    return distance


with open('2.txt', 'r') as f:
    program = f.readline().strip()
    new_program = ''

    # Count, how may of each instruction are there in the original program
    # And just recreate it from scratch
    # So if we have rybryb, we have r count 2, b count 2, and y count 2
    # Create r * 2 + b * 2 + y * 2
    for char in furthest_instructions:
        char_count = program.count(char)
        new_program += char * char_count

    print("Part 1:", send_robot(program))
    print("Part 2:", send_robot(new_program))
