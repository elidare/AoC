ANY = '?'
COLORS = ['r', 'o', 'y', 'g', 'b', 'v']
instructions = 0


def calculate_instructions(barcode):
    barcode_len = len(barcode)
    # If we have a barcode with only '???' or with one color, like '??b??', return 1
    if barcode.count(ANY) in (barcode_len, (barcode_len - 1)):
        return 1
    # If there are no '?", find the period
    if barcode.count(ANY) == 0:
        for i in range(barcode_len):
            possible_pattern = barcode[:i + 1]
            # If we have a pattern 'rgb', we will create a 10 // 3 + 1 = 4 repeats of 'rgb' and get 'rgbrgbrgbrgb'
            # with some extra length
            pattern_in_str_count = barcode_len // (i + 1) + 1
            # And then cut up to the original one and compare 2 strings. If it matches, we found a pattern
            if (possible_pattern * pattern_in_str_count)[:barcode_len] == barcode:
                return len(possible_pattern)

    # If there are colors and illegible colors, we need to have some fun

    return 0



with open('4.txt', 'r') as f:
    barcodes = [line.strip() for line in f.readlines()]

    for b in barcodes:
        instructions += calculate_instructions(b)

