import time


# Count time
start_time = time.time()


def press_button(button, current):
    # Oct
    if button == 'oct':
        return str(oct(int(current))[2:])  # Cut off # '0o'
    # Backspace
    elif button == 'bksp':
        return '0' if len(current) == 1 else current[:-1]
    # Multiply
    elif button.find('*') > -1:
        # Cutting off * from a number
        return str(int(current) * int(button[1:]))
    # Divide
    elif button.find('/') > -1:
        return str(int(current) // int(button[1:]))
    # Replace
    elif button.find('->') > -1:
        a, b = button.split('->')
        return ''.join([(b if ch == a else ch) for ch in list(current)])
    # Just a number
    return button if current == '0' else current + button


def part_1():
    # I'm raging and doing highly inefficient stuff
    numbers = set()

    # Let's be inefficient and run 3 cycles
    for b in buttons:
        current = '0'
        current_1 = press_button(b, current)
        numbers.add(int(current_1))

        for bb in buttons:
            current_2 = press_button(bb, current_1)
            numbers.add(int(current_2))

            for bbb in buttons:
                current_3 = press_button(bbb, current_2)
                numbers.add(int(current_3))

    print('Part 1:', sum(list(numbers)))


def part_2():
    numbers = set()
    # Hardcode. From the input, only this instruction will return something other than 0
    queue = [('0', '9')]  # (current_number, next_instruction)
    checked = set()

    while queue:
        instruction_set = queue.pop(0)

        # Calculate the number for the current set of instructions
        num = press_button(instruction_set[1], instruction_set[0])
        checked.add(instruction_set)

        if len(num) > 4:
            continue

        numbers.add(int(num))

        # Expand instructions
        for b in buttons:
            # May also check num and if it 0, do not append things that would do nothing
            if num == '0' and (b in ['oct', 'bksp'] or b.find('*') > -1 or b.find('/') > -1):
                continue
            # If we have no number to change, we don't need to check this button
            if b.find('->') > -1 and not set(list(num)).intersection(b.split('->')[0]):
                continue
            if (num, b) in checked:
                continue
            queue.append((num, b))

    print(sum(list(numbers)))


with open('5.txt', 'r') as f:
    buttons = [b[1:-1] for b in f.readline().strip().split()]

    part_1()
    part_2()

    # 127 seconds for part 2 for personal input. At least it works :_)
    print("--- %s seconds ---" % (time.time() - start_time))
