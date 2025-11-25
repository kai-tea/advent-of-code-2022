f = open("2.in", "r")
lines = []
for line in f:
    lines.append(line.strip())
f.close()
#print(lines)

x = 1
cycle = 0
cycles = [20, 60, 100, 140, 180, 220]
sum = 0

crt = []
for i in range(6):
    test = []
    for i in range(40):
        test.append(['.0'])
    crt.append(test)


def main():
    global cycle
    global x
    for line in lines:
        draw()
        check()
        if line[:4] == "addx":
            draw()
            check()
            x += int(line[4:])

    for line in crt:
        for el in line:
            print(*el, end="")
        print()
    print(sum)

def check():
    global cycle
    global sum
    global x
    cycle += 1
    if cycle in cycles:
        sum += cycle * x
        #print("sum:", cycle * x)
        #print(cycle, "x:", x)

def draw():
    global cycle
    global x
    if abs(cycle%40-x) <= 1:
        h = int(cycle/40)
        crt[h][cycle%40] = "#"

if __name__ == "__main__":
    main()