# https://www.reddit.com/r/adventofcode/s/KHHFSTRqsa
# https://www.reddit.com/r/adventofcode/s/CVbMsC9srK

import re
import time


# Count time
start_time = time.time()


def add_interval(numbers, intrvl):
    sorted_numbers = sorted(numbers, key=lambda tup: tup[0])
    print('sorted_numbers', sorted_numbers)
    ranges_count = len(numbers)
    new_numbers = []
    # Do we need one number or it will work with interval all the same? todo
    if False: # intrvl[0] == intrvl[1]:
        num = intrvl[0]
        if num + 1 < numbers[0][0]:  # If a number is less than the first range, and it is not expanding, add the number
            new_numbers.append((num, num))
            return new_numbers
        elif num - 1 > numbers[-1][1]:  # If a number is more than the last range, and it is not expanding, also add
            new_numbers.append((num, num))
            return new_numbers

        for j in range(ranges_count):
            rng = numbers[j]
            if j < ranges_count - 1:
                # If number is between ranges and shall unite them, e.g. (1, 3) - 4 - (5, 6) -> (1, 6)
                if rng[1] == num - 1 and numbers[j + 1][0] == num + 1:
                    new_numbers.append((rng[0], numbers[j + 1][1]))
                    continue
                # If number is between ranges and does not overlap with edges
                elif rng[1] < num - 1 and num + 1 < numbers[j + 1][0]:
                    new_numbers.append((num, num))
                    continue

            # expanding to the left
            if num + 1 == rng[0]:
                new_numbers.append((num, rng[1]))
                continue
            # expanding right
            elif rng[1] + 1 == num:
                new_numbers.append((rng[0], num))
                continue
            # if num is in range, do nothing and break
            elif rng[0] <= num <= rng[1]:
                continue
            # If nothing happened to the range, add it
            new_numbers.append((num, num))

    else:
        # Also probably can rely on min (min, new), max (max, new) for ranges
        # We have a new interval let's say (7, 9)
        # And what happens if we have [(3, 5), (8, 10)] -> [(3, 5), (7, 10)]
        # 1. interval[1] + 1 < first[0] -> add as is
        # 2. interval[0] - 1 > last[1] -> add as is
        # 3. In between, not touching
        # 4. Touching on edges -> unite
        # 5. Overlap -> min, max
        # 6. overlap over several intervals
        if intrvl[1] + 1 < numbers[0][0]:
            new_numbers.append((intrvl[0], intrvl[1]))
            return new_numbers
        elif intrvl[0] - 1 > numbers[-1][1]:
            new_numbers.append((intrvl[0], intrvl[1]))
            return new_numbers

        for k in range(ranges_count):
            rng = numbers[k]
            new_rng = intrvl
            if intrvl[1] == rng[0] or intrvl[1] + 1 == rng[0]:
                new_rng = (intrvl[0], rng[1])  # check previous and next, if exist
            elif rng[1] == intrvl[0] or rng[1] + 1 == intrvl[0]:
                new_rng = (rng[0], intrvl[1])  # check previous and next, if exist

            new_numbers.append(new_rng)
            return new_numbers



    return new_numbers


with open('11.txt', 'r') as f:
    instructions = []
    acc = 2026

    while True:
        # Cut 'acc = ', fix maths (acc + -359 becomes acc - 359), add else, and then eval
        instruction = f.readline().strip().replace('+ -', '- ')[6:]

        if not instruction:
            break

        instructions.append(instruction)

    for i in instructions:
        if i.count('if') > 0:
            i += ' else acc'

        acc = eval(i)

    print('Part 1:', acc)

    # Part 2
    # if we have acc = 10 - acc if acc < 333, then we will have (2016,2016) and (2026, 2026)
    number_ranges = [(2026, 2026)]
    for index in range(len(instructions) - 1, -1, -1):
        new_number_ranges = []
        instr = instructions[index]
        print('================Index', index, instr)
        val = [int(d) for d in re.findall(r'-?\d+', instr)][0]  # Get the number out of instruction
        eq = re.findall(r'[<>]\s-?\d+', instr)  # if condition, if exists

        # Reverse calculate all the ranges by val
        for interval in number_ranges:
            # if we have 'if', copy that range to the new, but check overlapping
            # do a def for adding overlapping
            if instr.count('if') > 0:
                print('New 0:', interval)
                new_number_ranges = add_interval(number_ranges, interval)

            # ### - acc
            if re.match(r'^-?\d+\s-\sacc', instr):
                new_interval = val - interval[0], val - interval[1]
                print('NEW 1:', new_interval, instr)
                new_number_ranges = add_interval(number_ranges, new_interval)

            # acc - #### becomes acc + ####
            # acc + #### becomes acc - ####
            elif re.match(r'^acc\s[-+]\s\d+', instr):
                sign = 1 if instr.count('-') > 0 else -1
                new_interval = interval[0] + val * sign, interval[1] + val * sign
                # Todo still check the resulting interval with if? currently it adds 2386 but it shouldn't. Why?
                print('NEW 2:', f'{new_interval}, {instr}')
                new_number_ranges = add_interval(number_ranges, new_interval)

        number_ranges = new_number_ranges[:]
        print('new number ranges:', number_ranges)

    print(number_ranges)

    # # Part 2
    # current_numbers = {2026}
    # for index in range(len(instructions) - 1, -1, -1):
    #     new_numbers = set()
    #     instr = instructions[index]
    #     print('================Index', index, instr)
    #     for num in current_numbers:
    #         val = [int(d) for d in re.findall(r'-?\d+', instr)][0]  # Get the number out of instruction
    #         # print(num, val)
    #         eq = re.findall(r'[<>]\s-?\d+', instr)
    #         print(eq)
    #         if len(eq):
    #             # print('NEW 1:', num, instr)
    #             # print(num, eval(f'{new_num} {eq[0]}'))
    #             if not eval(f'{num} {eq[0]}'):
    #                 new_numbers.add(num)
    #             # print('after if', new_numbers)
    #
    #         # #### - acc
    #         if re.match(r'^-?\d+\s-\sacc', instr):
    #             new_num = val - num
    #             # print('NEW 2:', new_num, instr, eq)
    #             if not len(eq) or len(eq) and eval(f'{new_num} {eq[0]}'):
    #                 new_numbers.add(new_num)
    #
    #         # acc - #### becomes acc + ####
    #         # acc + #### becomes acc - ####
    #         elif re.match(r'^acc\s[-+]\s\d+', instr):
    #             if instr.count('-') > 0:
    #                 new_num = num + val
    #             else:
    #                 new_num = num - val
    #             # instr = instr.replace('-', '+') if instr.count('-') > 0 else instr.replace('+', '-')
    #             # new_num = eval(instr)
    #             # print('NEW 3:', f'{new_num}, {instr}', eq)
    #             # print(f'{new_num} {eq}', eval(f'{new_num} {eq}'))
    #             if not len(eq) or len(eq) and eval(f'{new_num} {eq[0]}'):
    #                 new_numbers.add(new_num)
    #
    #     current_numbers = new_numbers
    #     # print(current_numbers, new_numbers)
    #
    # print('!!--', len(set(current_numbers)))
    # # print('!!--', len(set(current_numbers)))

    # all_numbers = set()
    # for n in current_numbers:
    #     acc = n
    #     for i in instructions:
    #         acc = calculate(i)
    #     if acc == 2026:
    #         all_numbers.add(n)
    #
    # print(len(all_numbers), all_numbers)

    print("--- %s seconds ---" % (time.time() - start_time))  #
