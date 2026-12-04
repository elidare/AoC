import time


ANY = '?'
COLORS = ['r', 'o', 'y', 'g', 'b', 'v']
instructions = 0

# Count time
start_time = time.time()


def calculate_instructions(barcode, barcode_minimum=1_000_000):
    barcode_len = len(barcode)

    # If we have a barcode with only '???' or with one color, like '??b??', return 1
    if barcode.count(ANY) in (barcode_len, (barcode_len - 1)):
        barcode_minimum = min(1, barcode_minimum)

    # If there are no '?", find the period
    if barcode.count(ANY) == 0:
        for i in range(barcode_len):
            possible_pattern = barcode[:i + 1]
            if len(possible_pattern) >= barcode_minimum:
                break
            # If we have a pattern 'rgb', we will create a 10 // 3 + 1 = 4 repeats of 'rgb' and get 'rgbrgbrgbrgb'
            # with some extra length
            pattern_in_str_count = barcode_len // (i + 1) + 1
            # And then find the barcode ('rgbrgbrgbr') in the resulting period ('rgbrgbrgbrgb')
            if barcode in (possible_pattern * pattern_in_str_count):
                barcode_minimum = min(len(possible_pattern), barcode_minimum)

    # If there are colors and illegible colors, we need to have some fun with recursion
    # Let's try to replace each ? with a color one by one
    if barcode.count(ANY) > 0:
        for color in COLORS:
            next_illegible = barcode.find(ANY)
            new_barcode = barcode[:next_illegible] + color + barcode[next_illegible + 1:]
            barcode_minimum = calculate_instructions(new_barcode, barcode_minimum)  # We love recursions (not)

    return barcode_minimum


def calculate_instructions_2(barcode):
    # Take 1 letter as a pattern, and compare it to the rest of the barcode char by char.
    # If the barcode[i] is a '?', continue comparing.
    # If the pattern[i] is a '?' and barcode[i] is a letter, update the pattern, continue comparing.
    # If the pattern[i] and barcode[i] are the same letters, continue comparing.
    # If the pattern[i] and barcode[i] are the different letters, continue to the next level.
    # Next level, compare 2 letters
    for i in range(len(barcode)):
        pattern = barcode[:i + 1]
        # TODO optimize: one for by barcode, iterate thru pattern, or take [index % len(pattern)]
        for j in range(i + 1, len(barcode), i + 1):
            # Here we are taking the rest of the barcode and compare pattern by barcode chunk
            reprint = True  # Let's assume it has a period
            for k in range(len(pattern)):
                if (j + k) >= len(barcode):
                    # We got to the end of the barcode
                    return len(pattern)

                if barcode[j + k] == ANY:
                    continue

                if pattern[k] == ANY:
                    pattern = pattern[:k] + barcode[j + k] + pattern[k + 1:]
                    continue

                if pattern[k] == barcode[j + k]:
                    continue

                if pattern[k] != barcode[j + k]:
                    reprint = False  # No, it hasn't
                    break

            if not reprint:
                break


with open('4.txt', 'r') as f:
    barcodes = [line.strip() for line in f.readlines()]
    barcodes_2 = ''.join(barcodes)

    # Part 1
    for b in barcodes:
        instructions += calculate_instructions(b)
    print('Part 1, Instructions:', instructions)
    # 78.7 seconds, well, at least it works. I'm not going to optimize it now

    # Part 2
    instructions_2 = calculate_instructions_2(barcodes_2)
    print('Part 2, Instructions:', instructions_2)
    # 0.008 seconds. Wow, I haven't even read reddit for that

    print("--- %s seconds ---" % (time.time() - start_time))
