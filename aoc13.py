f = open("2.in", "r")
lines = []
for line in f:
    if line != "\n":
        lines.append(eval(line.strip()))
f.close()

def main():
    ans1 = 0
    for i in range(0, len(lines), 2):
        if comp(lines[i], lines[i+1]):
            ans1 += int(i/2) + 1
    print("part1:", ans1)

    lines.append([[2]])
    lines.append([[6]])

    bubble()
    ans2 = 1
    for i in range(len(lines)):
        x = lines[i]
        if x == [[2]] or x == [[6]]:
            ans2 *= i+1
    print("part2:", ans2)

def comp(l, r):
    if type(l) == int and type(r) == int:
        if l < r: return True
        if l > r: return False

    if type(l) == list and type(r) == list:
        for i in range(len(l)):
            if i+1 > len(r): return False

            x = comp(l[i], r[i])    # return comp(l[i], r[i]) geht nicht :(
            if x: return True
            elif x is False: return False

        if len(l) < len(r): return True

    if type(l) == int and type(r) == list:
        x = comp([l], r)
        if x: return True
        elif x is False: return False

    if type(l) == list and type(r) == int:
        x = comp(l, [r])
        if x: return True
        elif x is False: return False

def bubble():
    for i in range(len(lines)):
        for j in range(len(lines)-1):
            if comp(lines[j+1], lines[j]):
                temp = lines[j]
                lines[j] = lines[j+1]
                lines[j+1] = temp

if __name__ == "__main__":
    main()
