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


with open('4.txt', 'r') as f:
    barcodes = [line.strip() for line in f.readlines()]

    for b in barcodes:
        instructions += calculate_instructions(b)

    print('Instructions:', instructions)
    print("--- %s seconds ---" % (time.time() - start_time))  # 78.7149600982666 seconds, well, at least it works
