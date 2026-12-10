def make_board(): #makes the board
    board = {}
    return board
def check(i, j, count): #checks if ok
    if (i, j) not in board:
        return True
    if count - board[(i,j)] < t:
        return False
    return True

def change_dir(prev, dir, d): #changes direction
    #d = previous direction e.g [0, 1]
    d = tuple(d)
    if dir == "F":
        change = d
        curr = []
        for k in range(2):
            curr.append(change[k]+ prev[k])
        return [change, curr[0], curr[1]] 
    if dir == "L":
        store = {(0,1):(-1,0),(-1,0):(0,-1),(0,-1):(1,0),(1, 0):(0, 1)}
        change = store[d]
        curr = []
        for k in range(2):
            curr.append(change[k]+ prev[k])
        return [change, curr[0], curr[1]]
    else:
        store = {(0,1):(1,0), (1,0):(0,-1),(0,-1):(-1,0),(-1,0):(0,1)}
        curr = []
        change = store[d]
        for k in range(2):
            curr.append(change[k]+ prev[k])
        return [change, curr[0], curr[1]]

def move(prev, dir, d): #moves the explorer
    tries = 0
    while tries < 4:
        curr = change_dir(prev, dir, d)
        #print(curr)
        d = curr.pop(0)
        io, jo = prev
        ip, jp = curr
        flag = check(ip, jp, board[(io,jo)])
        if flag:
            #print(io, jo, ip, jp)
            board[(ip,jp)] = board[(io,jo)] + 1
            return [0, d, ip, jp]
        dir = "R"
        tries += 1
    return [1, d, io, jo]

def instruction(j): #finds the correct instruction
    j += 1
    if j >= len(i):
        return j - len(i)
    return j
t, i, m = input().split()
t = int(t)
m = int(m)
board = make_board()
board[(2,2)] = 1
j = 0
flag = 0
curr = [2, 2]
d = [-1, 0]
for _ in range(m):
    res = move(curr, i[j], d)
    other = res.pop(0)
    d = res.pop(0)
    if other:
        res[0], res[1] = res[1] - 2, 4 - res[0] - 2
        print(tuple(res))
        flag = 1
        break
    curr = res
    j = instruction(j)
    #print(board)
if not flag:
    res[0], res[1] = res[1] - 2, 4 - res[0] - 2
    print(tuple(res))

# full mark solution