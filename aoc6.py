f = open("2.in", "r")
input = f.read()
f.close()

mark = []
markerlen = 14
for i in range(len(input)):
    c = input[i]
    if (len(mark) == markerlen):
        mark = mark[1:]     
    mark.append(c)
    test = [*set(mark)]
    if len(test) == markerlen and i >= markerlen:
        print(i+1)
        break
