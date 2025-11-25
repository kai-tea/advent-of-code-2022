f = open("2.in", "r")
lines = []
for line in f: lines.append(line.strip())
f.close()

#           x  y
head_pos = [0, 0]
#head_last = [0, 0]
#tail_pos = [0, 0]
segpos = [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0]]
lastpos = [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0], [0, 0]]
arr = [[0, 0]]
arr2 = []

def main():
    global head_pos
#    global head_last
#    global tail_pos
    global arr
    for move in lines:
        dir = (move[0])
        dis = int(move[1:])
        for i in range(dis):
            move_head(dir)
            for i in range(9):
                move_tail(i)

    for x in arr:
        x = (x[0], x[1])
        arr2.append(x)
    print("part2:", len(set(arr2)))

def move_tail(i):
    pos1 = segpos[i]
    pos2 = segpos[i - 1]
    x = abs(pos1[0] - pos2[0])
    y = abs(pos1[1] - pos2[1])
    if i == 0:
        if near(segpos[i], head_pos) is False:
            segpos[i] = head_last.copy()
    elif x >= 2 and y >= 2:
        if pos1[1] < pos2[1]:
            pos1[1] = pos2[1]-1
        else:
            pos1[1] = pos2[1]+1
        if pos1[0] < pos2[0]:
            pos1[0] = pos2[0]-1
        else:
            pos1[0] = pos2[0]+1
        #segpos[i] = pos1
        if i == 8: arr.append(segpos[i].copy())
    elif x >= 2:
        pos1[1] = pos2[1]
        if pos1[0] < pos2[0]:
            pos1[0] = pos2[0] - 1
        else:
            pos1[0] = pos2[0] + 1
        #segpos[i] = pos1
        if i == 8: arr.append(segpos[i].copy())
    elif y >= 2:
        pos1[0] = pos2[0]
        if pos1[1] < pos2[1]:
            pos1[1] = pos2[1] - 1
        else:
            pos1[1] = pos2[1] + 1
        #segpos[i] = pos1
        if i == 8: arr.append(segpos[i].copy())
    #print("test:", segpos)
    #print("a", arr)

def move_head(d):
    global head_last
    global head_pos
    head_last = head_pos.copy()
    if d == "U":
        head_pos[1] += 1
    elif d == "D":
        head_pos[1] -= 1
    elif d == "R":
        head_pos[0] += 1
    else:
        head_pos[0] -= 1

def near(pos1, pos2):
    x = pos1[0] - pos2[0]
    y = pos1[1] - pos2[1]
    if abs(x) <= 1 and abs(y) <= 1:
        return True
    return False

if __name__ == "__main__":
    main()
