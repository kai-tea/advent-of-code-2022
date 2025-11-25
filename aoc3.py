f = open("input2.txt", "r")
lines = []
for line in f:
    lines.append(line.strip())


def get_prio(char):
    chardec = ord(char)
    if char.islower(): #chardec >= 97 and chardec <= 97+27:
        prio = chardec - 96
        return prio
    else:
        prio = chardec - 65 + 27
        return prio

        
sum = 0
i = 0
for str in range(len(lines)//3):
    x = False
    for i1 in lines[i]:
        for i2 in lines[i+1]:
            for i3 in lines[i+2]:
                if i1 == i2 == i3 and x == False:
                    sum += get_prio(i1)
                    #print(get_prio(i1))
                    #print(i1)
                    x = True
    i += 3
f.close()

print(sum)