f = open("1.in", "r")
lines = []
for line in f:
    lines.append(line.strip())
f.close()
print(lines)

len_ver = len(lines)
len_hor = len(lines[0])
def part1(h, y_cor, x_cor):
    top = True
    for iy in range(y_cor):
        if h <= int(lines[iy][x_cor]):
            top = False
            break
    if top is True: return True
    bottom = True

    for iy in range(y_cor+1, len_ver):
        if h <= int(lines[iy][x_cor]):
            bottom = False
            break
    if bottom is True: return True

    left = True
    line = lines[y_cor]
    for ix in range(x_cor):
        if h <= int(line[ix]):
            left = False
            break
    if left is True: return True

    right = True
    line = lines[y_cor]
    for ix in range(x_cor+1, len_ver):
        if h <= int(line[ix]):
            right = False
            break
    if right is True: return True
    return False

def check_top(h, y_cor, x_cor):
    top = True
    tx = 0
    for iy in reversed(range(y_cor)):
        tx += 1
        if h <= int(lines[iy][x_cor]):
            top = False
            break
    return tx

def check_bottom(h, y_cor, x_cor):
    bottom = True
    bx = 0
    for iy in range(y_cor+1, len_ver):
        bx += 1
        if h <= int(lines[iy][x_cor]):
            bottom = False
            break
    return bx

def check_left(h, y_cor, x_cor):
    left = True
    lx = 0
    line = lines[y_cor]
    for ix in reversed(range(x_cor)):
        lx += 1
        if h <= int(line[ix]):
            left = False
            break
    return lx

def check_right(h, y_cor, x_cor):
    right = True
    rx = 0
    line = lines[y_cor]
    for ix in range(x_cor+1, len_ver):
        rx += 1
        c = line[ix]
        if h <= int(c):
            right = False
            break
    return rx

inner = 0
max = 0
for i in range(1, len(lines)-1):
    line = lines[i]
    for j in range(1, len(line)-1): # 1 2 3 ...
        h = int(line[j])
        top = check_top(h, i, j)
        bottom = check_bottom(h, i, j)
        left = check_left(h, i, j)
        right = check_right(h, i, j)
        score = top * bottom * left * right
        if score > max:
            max = score


print("part2:", max)
outer = 2*len_hor + 2*len_ver - 4
visable = inner + outer

print("inner:", inner)
print("outer:", outer)
print("vis:", visable)


