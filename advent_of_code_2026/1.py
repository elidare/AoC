import math

ids = {}

with open('1.txt', 'r') as f:
    while True:
        line = f.readline().strip()

        if not line:
            break

        if not ids.get(line):
            ids[line] = 1
        else:
            ids[line] += 1

    sorted_ids = {k: v for k, v in sorted(ids.items(), key=lambda item: item[1], reverse=True)}

    # Part 1: Find the 3 most popular items
    ids_most = list(int(i) for i in sorted_ids.keys())[:3]
    print("Part 1:", math.prod(ids_most))

    # Part 2: Find the 3 least popular items
    ids_least = list(int(i) for i in sorted_ids.keys())[-3:]
    print("Part 2:", math.prod(ids_least))
