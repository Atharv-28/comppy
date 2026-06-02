def lcd_display(size, number):
    rows = 2 * size + 3

    # Segment map:
    # top, upper-left, upper-right, middle,
    # lower-left, lower-right, bottom
    segments = {
        '0': [1,1,1,0,1,1,1],
        '1': [0,0,1,0,0,1,0],
        '2': [1,0,1,1,1,0,1],
        '3': [1,0,1,1,0,1,1],
        '4': [0,1,1,1,0,1,0],
        '5': [1,1,0,1,0,1,1],
        '6': [1,1,0,1,1,1,1],
        '7': [1,0,1,0,0,1,0],
        '8': [1,1,1,1,1,1,1],
        '9': [1,1,1,1,0,1,1],
    }

    for r in range(rows):
        line = ""

        for digit in number:
            seg = segments[digit]

            if r == 0:  # top
                line += " " + ("-" * size if seg[0] else " " * size) + " "

            elif r < rows // 2:  # upper part
                line += ("|" if seg[1] else " ") + \
                        (" " * size) + \
                        ("|" if seg[2] else " ")

            elif r == rows // 2:  # middle
                line += " " + ("-" * size if seg[3] else " " * size) + " "

            elif r < rows - 1:  # lower part
                line += ("|" if seg[4] else " ") + \
                        (" " * size) + \
                        ("|" if seg[5] else " ")

            else:  # bottom
                line += " " + ("-" * size if seg[6] else " " * size) + " "

            line += " "

        print(line)


print("LCD Output:")
lcd_display(7, "7")