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
