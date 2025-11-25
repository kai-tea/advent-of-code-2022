import time
start_time = time.time()

def main():
    f = open("2.in", "r")
    lines = []
    for line in f:
        lines.append(line.strip())
    f.close()

    #ms = []
    items = []
    op = []
    test = []
    true = []
    false = []
    scores = []
    monkeys = 0

    for i in range(0, len(lines), 7):
        # print(lines[i])
        monkey = lines[i][-2]
        xitems = lines[i+1][16:].split(", ")
        xop = lines[i+2].split(" ")
        opx = xop[4:]
        xt = lines[i+3].split(" ")
        xtest = xt[3]
        xtrue = lines[i+4].split(" ")
        if_true = xtrue[5]
        xfalse = lines[i+5].split(" ")
        if_false = xfalse[5]
        #ms.append([0, xitems, opx, xtest, if_true, if_false])
        items.append(xitems)
        op.append(opx)
        test.append(xtest)
        true.append(if_true)
        false.append(if_false)
        scores.append(0)
        monkeys += 1

    X = 1
    for n in test:
        X *= int(n)

    print(op)

    rounds = 10000
    for round in range(rounds):
        for i in range(monkeys):
            for item in items[i]:
                worry = int(item)
                if op[i][0] == "*":
                    worry *= worry if op[i][-1] == "old" else int(op[i][-1])
                else:
                    worry += worry if op[i][-1] == "old" else int(op[i][-1])
                worry = worry % X
                if worry % int(test[i]) == 0:
                    items[int(true[i])].append(worry)
                else:
                    items[int(false[i])].append(worry)
                scores[i] += 1
            items[i].clear()

    scores.sort()
    print(scores[-1]*scores[-2])

main()
print("--- %s seconds ---" % (time.time() - start_time))

"""for round in range(rounds):
    #print(round, "/", rounds)
    for i in range(monkeys):
        for item in range(len(items[i])):
            worry = int(items[i][0])
            if op[i][0] == "*":
                worry *= worry if op[i][1] == "old" else int(op[i][1]) # |||
            else:
                worry += worry if op[i][1] == "old" else int(op[i][1])
            #worry = worry//3
            x = worry%int(test[i])
            items[int(true[i]) if x == 0 else int(false[i])].append(x) #if x == 0 else items[int(false[i])].append(x)
            del items[i][0]
            scores[i] += 1"""
"""    print()
    for m in ms:
        print(m)
    print()"""

"""    print(scores)
    for round in range(20):
        for m in ms:
            for i in range(len(m[1])): #while len(m[1]) > 0:
                worry = int(m[1][0])
                if m[2][0] == "*":
                    worry *= worry if m[2][1] == "old" else int(m[2][1])
                else:
                    worry += worry if m[2][1] == "old" else int(m[2][1])
                worry = worry//3
                ms[int(m[4]) if worry%int(m[3]) == 0 else int(m[5])][1].append(worry)
                del m[1][0]
                m[0] += 1"""

"""    
    rounds = 10000
    for round in range(rounds):
        print(round+1, "/", rounds)
        for i in range(len(ms)):
            m = ms[i]
            for j in range(len(m[1])): #while len(m[1]) > 0:
                worry = int(m[1][0])
                if m[2][0] == "*":
                    worry *= worry if m[2][1] == "old" else int(m[2][1])
                    
                else:
                    worry += worry if m[2][1] == "old" else int(m[2][1])
                #worry = worry//3
                #ms[int(m[4]) if worry%int(m[3]) == 0 else int(m[5])][1].append(worry)
                if worry%int(m[3]) == 0:
                    ms[int(m[4])][1].append(int(m[3]))
                else:
                    ms[int(m[5])][1].append(worry)
                del m[1][0]
                scores[i] += 1
 """