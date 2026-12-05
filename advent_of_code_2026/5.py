def button_pressed(button, current):
    # Oct
    if button == 'oct':
        current = str(int(current, 8))
    # Backspace
    elif button == 'bksp':
        current = '0' if len(current) == 1 else current[:-1]
    # Multiply
    elif button.find('*') > -1:
        # Cutting off * from a number
        current = str(int(current) * int(button[1:]))
    # Divide
    elif button.find('/') > -1:
        current = str(int(current) // int(button[1:]))
    # Replace
    elif button.find('->') > -1:
        a, b = button.split('->')
        current = ''.join([b if ch == a else a for ch in list(current)])
    # Just a number
    else:
        current = button if current == '0' else current + button

    return current


with open('5.txt', 'r') as f:
    buttons = [b[1:-1] for b in f.readline().strip().split()]
    numbers_sum = 0
    results = []  # [[[commands], number], [[next list of commands], number]]
    max_commands = 2

    # Here's what you can do.
    # create a set of commands for possible numbers. Or a list, so you can have an intermediate result already.
    # Or! create a list of 1 command, gather sums. Then expand this list to 2 commands, calculate sums.
    # expand to 3 commands

    # for b in buttons:
    #     # On the fist level, when we have '0'
    #     # We might omit everything that will not change it -- or not
    #     if not (b.isdigit() or b.find('->') > -1 and b[0] == '0'):
    #         continue
    #
    #     current = button_pressed(b, '0')

    for i in range(max_commands):

        for b in buttons:
            if not len(results):
                results.append([[b], button_pressed(b, '0')])
            else:
                pass  # Somehow, get a result from the list and apply new button
        for r in results:
            numbers_sum += int(r[1])

    print(results, numbers_sum)


