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


with open('5.txt', 'r') as f:
    buttons = [b[1:-1] for b in f.readline().strip().split()]
    numbers_sum = 0
    # I'm raging and doing highly inefficient stuff
    numbers = set()  # Easy to gather numbers to a set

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


