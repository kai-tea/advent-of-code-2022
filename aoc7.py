f = open("2.in", "r")
lines = []
for line in f:
    lines.append(line.strip())
f.close()
print(lines)

c_path = []
files = []
dirs = [[None]]

def part1():
    sum = 0
    for t in dirs:
        if t[1] <= 100000:
            sum += t[1]
    return sum

def part2():
    return min[0]

def add(path, size):
    for i in range(len(dirs)):
        if dirs[i][0] == path:
            dirs[i][1] += size
            return
    dirs.append([path, size])
    return

for i in range(len(lines)):
    line = lines[i].split()
    lx = line[0]
    if lx == "dir":
        continue
    if lx == "$":
        if line[1] == "cd":
            if line[2] == "..":
                c_path.pop()
            else:
                c_path.append(line[2])
        continue
    f_size = line[0]
    path = c_path.copy()
    path.append(f_size)
    files.append(path)

for path in files:
    xpath = ""
    size = path[-1]
    for i in range(len(path)-1):
        xpath += path[i] + "/"
        add(xpath, int(size))

used_s = 0
for f in files:
    if f[0] == "/":
        used_s += int(f[-1])
del dirs[0]

max_s = 70000000
req_s = 30000000
for t in dirs:
    if t[0] == "//":
        used_s = t[1]
        break
min = []
for t in dirs:
    s = t[1]
    n = used_s - (max_s - req_s)
    if s >= n:
        min.append(s)
min.sort()

print(files)
print("part1: ", part1())
print("part2: ", min[0])