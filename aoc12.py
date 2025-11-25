f = open("2.in", "r")
lines = []
for line in f:
    temp = []
    for c in line.strip():
        temp.append(c)
    lines.append(temp)
f.close()


def up(i, j):
    return lines[i - 1][j] if i > 0 else "|"


def down(i, j):
    return lines[i + 1][j] if i < len(lines) - 1 else "|"


def right(i, j):
    return lines[i][j + 1] if j < len(lines[0]) - 1 else "|"


def left(i, j):
    return lines[i][j - 1] if j > 0 else "|"


S_pos = [0, 0]
E_pos = [0, 0]
for i in range(len(lines)):
    for j in range(len(lines[0])):
        if lines[i][j] == "S":
            S_pos = [i, j]
            lines[i][j] = "a"
        elif lines[i][j] == "E":
            E_pos = [i, j]
            lines[i][j] = "z"

visited = [[S_pos[0], S_pos[1]]]
arr = [[0, S_pos]]
hitch_min = 1e9
for i in range(len(lines)):
    for j in range(len(lines[0])):
        if lines[i][j] == "a":
            S_pos = [i, j]
            visited = [[S_pos[0], S_pos[1]]]
            arr = [[0, S_pos]]
            for el in (arr):
                #p = arr[k]
                c = el[1][0]
                r = el[1][1]
                steps = el[0] + 1
                curr = lines[c][r]
                if [c, r] == E_pos:
                    if steps-1 < hitch_min:
                        hitch_min = steps-1
                        print(steps-1)
                    break
                if ord(up(c, r)) - ord(curr) <= 1:
                    p = [c - 1, r]
                    if p not in visited:
                        visited.append(p)
                        arr.append([steps, p])
                if ord(down(c, r)) - ord(curr) <= 1:
                    p = [c + 1, r]
                    if p not in visited:
                        visited.append(p)
                        arr.append([steps, p])
                if ord(right(c, r)) - ord(curr) <= 1:
                    p = [c, r + 1]
                    if p not in visited:
                        visited.append(p)
                        arr.append([steps, p])
                if ord(left(c, r)) - ord(curr) <= 1:
                    p = [c, r - 1]
                    if p not in visited:
                        visited.append(p)
                        arr.append([steps, p])
print("part2:", hitch_min)
