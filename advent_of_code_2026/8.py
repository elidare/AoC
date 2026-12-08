with open('8.txt', 'r') as f:
    pswd_input = f.readlines()

    seed = pswd_input[0].split(':')[1].strip()
    password_start = int(pswd_input[1].split(':')[1].strip()) - 1  # Minus 1 because Nth letter is N - 1 index
    password_length = int(pswd_input[2].split(':')[1].strip())
    step = 0

    while True:
        seed += seed[step:step * 2 + 1][::-1]
        step += 1

        if len(seed) >= password_start + password_length:
            break

    print('Part 1:', seed[password_start:password_start + password_length])
