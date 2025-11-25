f = open("input2.txt", "r")
sum = 0
for x in f:
    if x[0] == "A":
        #sum += 1
        if x[2] == "Z":
            sum += 6+2
        elif x[2] == "Y":
            sum += 3+1
        else:
            sum += 3
        #print(sum)
    elif x[0] == "B":
        #sum += 2
        if x[2] == "Z":
            sum += 6+3
        elif x[2] == "Y":
            sum += 3+2
        else:
            sum += 1
        #print(sum)
    elif x[0] == "C":
        #sum += 3
        if x[2] == "Z":
            sum += 6+1
        elif x[2] == "Y":
            sum += 3+3
        else:
            sum += 2
        #print(sum)
f.close()

print(sum)