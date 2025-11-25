#cargo = [["z", "n"], ["m", "c", "d"], ["p"]]
cargo = [["r", "g", "h", "q", "s", "b", "t", "n"],
         ["h", "s", "f", "d", "p", "z", "j"],
         ["z", "h", "v"],
         ["m", "z", "j", "f", "g", "h"],
         ["t", "z", "c", "d", "l", "m", "s", "r"],
         ["m", "t", "w", "v", "h", "z", "j"],
         ["t", "f", "p", "l", "z"],
         ["q", "v", "w", "s"],
         ["w", "h", "l", "m", "t", "d", "n", "c"]]
print(cargo)

for move in lines:                      # part 2
    count = int(move[1])
    from_s = int(move[3])-1
    to_s = int(move[5])-1
    for i in reversed(range(count)):    # 3 2 1 0
        crate = cargo[from_s][-(i+1)]   # -4 -3 -2 -1
        del cargo[from_s][-(i+1)]
        cargo[to_s].append(crate)


for stack in cargo:
    print(stack[-1], end = '')

"""    
      
    for i in range(count):              # part1
        if len(cargo[from_s]) != 0:
            crate = cargo[from_s][-1]   
            del cargo[from_s][-1]       
            #print(crate)
            cargo[to_s].append(crate)"""
