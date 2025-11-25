f = open("2.in", "r")
lines = []
for line in f:
    lines.append(line.strip())
f.close()
print(lines)

arr = []
for line in lines:
    carr = line.split(",")
    #print(carr)
    for c in carr:
        x = c.split("-")
        #print(x)
        arr.append(x)

# a1                a2
#       b1  b2
# b1                b2
#       a1  a2

# a1        a2
#       b1      b2

# 6-6 4-6 2 0
# 1-2 3-4 -2 -2 2 2
# 1-3 2-4 -1 -1
# 2-2 3-3 -1 -1

# 6-6 4-6 0 2
# 1-2 3-4 -3 -1
# 1-3 2-4 -3 1 3 -1
# 2-2 3-3 -1 -1 1 1
i = 0
sum = 0
while i < len(arr):
    a1 = int(arr[i][0])  #11
    a2 = int(arr[i][1])  #11
    b1 = int(arr[i+1][0])#9
    b2 = int(arr[i+1][1])#13
    #print(i, " ", a1, "-", a2, "-", b1, "-", b2)
    x1 = a1 - b1    #part1
    x2 = a2 - b2
    xx1 = a1 - b2   #part2
    xx2 = a2 - b1
    if not(xx1 < 0 and xx2 < 0 or xx1 > 0 and xx2 > 0):
        sum += 1
    i += 2

print(arr)
print(sum)