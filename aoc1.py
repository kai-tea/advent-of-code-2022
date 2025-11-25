f = open("input2.txt", "r")
cal = 0
max = 0
arr = []
for x in f:
    if x != "\n":
        cal = cal + int(x)
    if x == "\n":
        arr.append(cal)
        if cal > max:
            max = cal
        cal = 0

arr.sort(reverse=True)
print(arr[0]+arr[1]+arr[2])

#print(arr)
#print(max)
f.close()
