lines = []
with open("2.in", "r") as f:
    for line in f:
        temp = line.strip().split("->")
        lines.append(temp)

for i in range(len(lines)):
    for j in range(len(lines[i])):
        lines[i][j] = lines[i][j].split(",")


def part1():
    rocks1 = rocks.copy()
    p1 = 0
    stop = False
    while True:
        current = [500, 0]
        while True:
            x, y = current
            if y > ymax:
                stop = True
                break
            if [x, y + 1] not in rocks1:
                current = [x, y + 1]
                continue
            elif [x - 1, y + 1] not in rocks1:
                current = [x - 1, y + 1]
                continue
            elif [x + 1, y + 1] not in rocks1:
                current = [x + 1, y + 1]
                continue
            rocks1.append(current)
            p1 += 1
            break
        if stop: break
    return p1


rocks = []
for line in lines:
    for i in range(len(line)-1):
        x1 = int(line[i][0])
        y1 = int(line[i][1])
        x2 = int(line[i+1][0])
        y2 = int(line[i+1][1])

        if x1 == x2:
            if y1 < y2:
                for i in range(y1, y2+1):
                    if [x1, i] not in rocks:
                       rocks.append([x1, i])
            else:
                for i in range(y2, y1+1):
                    if [x1, i] not in rocks:
                        rocks.append([x1, i])
        if y1 == y2:
            if x1 < x2:
                for i in range(x1, x2 + 1):
                    if [i, y1] not in rocks:
                        rocks.append([i, y1])
            else:
                for i in range(x2, x1 + 1):
                    if [i, y1] not in rocks:
                        rocks.append([i, y1])

ymax = max(y for x, y in rocks)

print("part1:", part1())

rocks2 = rocks.copy()
p2 = 0
stop = False
while True:
    current = [500, 0]
    p2 += 1
    if p2 % 100 == 0: print(p2)
    while True:
        x, y = current
        if y == ymax+1:
            rocks2.append(current)
            break
        if [x, y + 1] not in rocks2:
            current = [x, y + 1]
            continue
        elif [x - 1, y + 1] not in rocks2:
            current = [x - 1, y + 1]
            continue
        elif [x + 1, y + 1] not in rocks2:
            current = [x + 1, y + 1]
            continue
        rocks2.append(current)
        if current == [500, 0]:
            stop = True
        break
    if stop: break

print("part2:", p2)     # >20min Laufzeit 27976
