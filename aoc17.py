# 24.02.2023

pattern = []
with open("2.in") as file:
    pattern = file.read()
#print(pattern)

rocks = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],           #   -
    [(0, 1), (1, 0), (1, 1), (1, 2), (2, 1)],   #   +
    [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],   #   _|
    [(0, 0), (0, 1), (0, 2), (0, 3)],           #   |
    [(0, 0), (1, 0), (0, 1), (1, 1)]            #   #
]

"""
#  0123456  #    3
|           |    2
|           |    1
+  -------  +    0
"""

d = {">": 1, "<": -1}
solid = [(0, 0)]


def main():
    i = 0
    i_pattern = 0
    while i < 2022:  # 2022: #2022 rocks
        if i % 100 == 0: print(i)
        tetris_bl = [list(pos) for pos in rocks[i % 5]]
        i += 1

        y_max = max([y for x, y in solid])
        move(tetris_bl, 2, y_max+4)

        while True:  # block falls
            x_dir = d[pattern[i_pattern % len(pattern)]]
            i_pattern += 1

            if collision(tetris_bl, x_dir, 0) is False:
                move(tetris_bl, x_dir, 0)

            if collision(tetris_bl, 0, -1) is False:
                move(tetris_bl, 0, -1)
            else:
                solid.extend([tuple(bl) for bl in tetris_bl])
                #print("s:", solid)
                break

    print(max([y for x, y in solid]))


def move(arr, x, y):
    for pos in arr:
        pos[0] += x
        pos[1] += y


def collision(arr, x, y):
    for pos in arr:
        if pos[1]+y == 0:  # ground
            return True
        if pos[0]+x < 0 or pos[0]+x > 6:    # wall
            return True
        if (pos[0]+x, pos[1]+y) in solid:
            return True
    return False


if __name__ == "__main__":
    main()
