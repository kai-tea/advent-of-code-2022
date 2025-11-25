lava = []
with open("2.in", "r") as f:
    for line in f:
        lava.append(eval("["+line.strip()+"]"))

d = [[1, 0, 0], [-1, 0, 0],
     [0, 1, 0], [0, -1, 0],
     [0, 0, 1], [0, 0, -1]]
ad = [
    [1, 0, 0], [-1, 0, 0],
    [0, 1, 0], [0, -1, 0],
    [0, 0, 1], [0, 0, -1],
    [1, -1, 1], [1, -1, 0], [1, -1, -1],
    [1, 0, 1], [1, 0, -1],
    [1, 1, 1], [1, 1, 0], [1, 1, -1],
    [0, -1, 1], [0, -1, -1], [0, 1, 1], [0, 1, -1],
    [-1, -1, 1], [-1, -1, 0], [-1, -1, -1],
    [-1, 0, 1], [-1, 0, -1],
    [-1, 1, 1], [-1, 1, 0], [-1, 1, -1],
]


def main():
    print("part1:", part1())

    surf_blocks = []
    for x,y,z in lava:
        for dx in ad:
            pos = [x+dx[0], y+dx[1], z+dx[2]]
            if pos not in lava and pos not in surf_blocks:
                surf_blocks.append(pos)

    for pos in surf_blocks:
        if blocked(pos) is False:
            start = pos
            break

    exterior = [start]
    queue = [start]
    while queue:
        x = queue[0][0]
        y = queue[0][1]
        z = queue[0][2]
        del queue[0]

        for dx in d:
            pos = [x+dx[0], y+dx[1], z+dx[2]]
            if pos in surf_blocks and pos not in exterior:
                exterior.append(pos)
                queue.append(pos)

    ans2 = 0
    for x,y,z in lava:
        for dx in d:
            pos = [x+dx[0], y+dx[1], z+dx[2]]
            if pos in exterior:
                ans2 += 1
    print("part2:", ans2)


def part1():
    ans1 = 0
    for x,y,z in lava:
        for dx in d:
            pos = [x+dx[0], y+dx[1], z+dx[2]]
            if pos not in lava:
                ans1 += 1
    return ans1


def blocked(p):
    x = p[0]
    y = p[1]
    z = p[2]
    blcked = 0
    for bx, by, bz in lava:
        if x > bx and y == by and z == bz: blcked += 1
        if x < bx and y == by and z == bz: blcked += 1
        if y > by and x == bx and z == bz: blcked += 1
        if y < by and x == bx and z == bz: blcked += 1
        if z > bz and x == bx and y == by: blcked += 1
        if z < bz and x == bx and y == by: blcked += 1
    if blcked < 6:
        return True
    return False


if __name__ == "__main__":
    main()
