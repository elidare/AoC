from cmath import *


def find(s, ch):
    return [i for i, ltr in enumerate(s) if ltr == ch]


with open('8.txt', 'r') as f:
    pswd_input = f.readlines()

    seed = original_seed = pswd_input[0].split(':')[1].strip()
    password_start = int(pswd_input[1].split(':')[1].strip()) - 1  # Minus 1 because Nth letter is N - 1 index
    password_start_2 = password_start + 100000000000000
    password_start_pseudo = 14142136 + 14142136 - 1
    password_length = int(pswd_input[2].split(':')[1].strip())
    step = 0

    while True:
        seed += seed[step:step * 2 + 1][::-1]
        step += 1

        if len(seed) >= password_start + password_length:
            break

    print('Part 1:', seed[password_start:password_start + password_length])
    print(find(seed, 'a'))
    print(find(seed, 'b'))
    print(find(seed, 'c'))
    print(find(seed, 'd'))
    print(find(seed, 'e'))



    # x ** 2 + x - 2 * (password_start_2 - len(original_seed)) >= 0
    # print((password_start_2 - len(original_seed)) * 2)  # 200000000000108
    # D = 1 ** 2 - 4 * 1 * (-200000000000108)
    # x1 = (-1 + sqrt(D)) / (2 * 1)
    # x2 = (-1 - sqrt(D)) / (2 * 1)
    #
    # print(x1, x2)

    # I need 14142136 steps, and the last step adds 14142136 chars starting from 14142136th char.
    # step N 14142136 starts from (14142136 - 1) index and takes it to (14142136 * 2)
    # No, I need to know the offset, because the 14142136th char will be copied as last
    # After step N 14142135 (previous one) I'll have 5 + (1 + 14142135) * 14142135 / 2 = 99999998250185 chars
    # So, the password is that 14142136 chars[]
    # To have 100000000000060 + 8 - 1 chars, I need to add 1749882 chars, and the last 8 of these 1749882 are the password
    # Step 14142135
    # Has 14142136 + 14142136 - 1 chars now, and I need the last 1749882

    # print(5 + (1 + 14142135) * 14142135 / 2)
    # print(100000000000067 - 99999998250185)

    # ALL WRONG





