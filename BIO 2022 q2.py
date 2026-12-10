#semi correct solution passes 11/15

import copy
#from collections import deque

def make_board(): #col, row, direction
    temp = [0] * 6
    hex = [temp.copy() for i in range(5)]
    board = [copy.deepcopy(hex) for i in range(5)]
    return board

def even_odd(i): #indentation
    if i % 2 == 0:
        return True
    return False

def direction(k): #finds corresponding direction
    store = {1:4, 2:5, 3:6, 4:1, 5:2, 6:3}
    return store[k + 1] - 1

def hexagon(i, j, k): #finds the corespond index of edge
    opposite = direction(k)
    if even_odd(i):
        if k == 0:
            return  i-1,j, opposite
        if k == 1:
            return i, j+1, opposite
        if k == 2:
            return i+1, j, opposite
        if k == 3:
            return i+1, j-1, opposite
        if k == 4:
            return i, j-1, opposite
        if k == 5:
            return i-1, j-1, opposite
    else:
        if k == 0:
            return i-1, j+1, opposite
        if k == 1:
            return i, j+1, opposite
        if k == 2:
            return i+1, j+1, opposite
        if k == 3:
            return i+1, j, opposite
        if k == 4:
            return i, j-1, opposite
        if k == 5:
            return i-1, j, opposite
         
def ok(i, j, k): #check if within list index
    if i < 0 or i >= 5:
        return False
    if j < 0 or j >= 5:
        return False
    if k < 0 or k >= 6:
        return False
    return True

def corresponding_side(i, j, k): #turns corresponding index of edge into same state
    io, jo, ko = hexagon(i,j,k)
    if ok(io, jo, ko):
       board[io][jo][ko] = board[i][j][k]
    return     

def turn_index(n): #turns int into an index for the table
    i = n // 5
    j = n % 5
    return i, j

def edge_next(edge, state): #finds next edge e.g 6->5
    if state == "r":
        edge += 1
        if edge > 5:
            edge -= 6
    else:
        edge -= 1
        if edge < 0:
            edge += 6
    return edge

def count_index(state): #finds the correct next index for counter
    global red, blue, r, b
    if state == "r":
        red += r
        if red >= 25:
            red -= 25
    else:
        blue += b
        if blue >= 25:
            blue -= 25
    return

r, b = map(int, input().split())
s,f = map(int, input().split())
board = make_board()
red = 0 #counter
red_edge = 0
blue = 24 #counter
blue_edge = 5
for round in range(s):
    ri, rj = turn_index(red)
    board[ri][rj][red_edge] = 1
    corresponding_side(ri,rj,red_edge)
    red_edge = edge_next(red_edge, "r")
    count_index("r")

    bi, bj = turn_index(blue)
    board[bi][bj][blue_edge] = -1
    corresponding_side(bi, bj, blue_edge)
    blue_edge = edge_next(blue_edge, "b")
    count_index("b")
#print(board)
#skirmish done
def control(temp): #sum of total board hexagons
    red_total, blue_total = 0, 0
    for i in range(5):
        for j in range(5):
            total = sum(temp[i][j])
            if total > 0:
                red_total += 1
            elif total < 0:
                blue_total += 1
    return red_total, blue_total

def feud_red():
    red_total, blue_total = control(board)
    poss1 = [] #+2 0
    poss2 = [] #+1 -1
    poss3 = [] #+1 0
    poss4 = [] #0 2 edge
    poss5 = [] #0 1 edge
    possDict = {}
    for i in range(5):
        for j in range(5):
            for k in range(6):
                if board[i][j][k] == 0:
                    io, jo, ko = hexagon(i, j, k)
                    # Check if neighboring edge is also empty (for border edges)
                    if ok(io, jo, ko) and board[io][jo][ko] != 0:
                        continue  # Skip if neighbor edge is already owned
                    temp = copy.deepcopy(board)
                    if ok(io, jo, ko):
                        temp[i][j][k] = 1
                        temp[io][jo][ko] = 1
                        rcurr, bcurr = control(temp)
                        possDict[(i,j,k)] = (io, jo, ko)
                        if rcurr == red_total +2:
                            poss1.append((i,j,k))
                        elif rcurr == red_total + 1 and bcurr == blue_total - 1:
                            poss2.append((i,j,k))
                        elif rcurr == red_total + 1 and bcurr == blue_total:
                            poss3.append((i,j,k))
                        else:
                            poss4.append((i,j,k))
                    else:
                        temp[i][j][k] = 1
                        rcurr, bcurr = control(temp)
                        if rcurr == red_total + 1:
                            poss3.append((i,j,k))
                        else:
                            poss5.append((i,j,k))

    # Sort each priority list by hexagon number (i*5+j) then direction (k), lowest first for red
    poss1.sort(key=lambda x: (x[0]*5 + x[1], x[2]))
    poss2.sort(key=lambda x: (x[0]*5 + x[1], x[2]))
    poss3.sort(key=lambda x: (x[0]*5 + x[1], x[2]))
    poss4.sort(key=lambda x: (x[0]*5 + x[1], x[2]))
    poss5.sort(key=lambda x: (x[0]*5 + x[1], x[2]))

    total_possible = poss1 + poss2 + poss3 + poss4 + poss5
    if len(total_possible) == 0:
        return []
    if total_possible[0] in possDict:
        return [total_possible[0], possDict[total_possible[0]]]
    return [total_possible[0]]

def feud_blue():
    red_total, blue_total = control(board)
    poss1 = [] #+2 0
    poss2 = [] #+1 -1
    poss3 = [] #+1 0
    poss4 = [] #0 2 edge
    poss5 = [] #0 1 edge
    possDict = {}
    for i in range(4, -1 ,-1):
        for j in range(4, -1, -1):
            for k in range(5, -1, -1):
                if board[i][j][k] == 0:
                    io, jo, ko = hexagon(i, j, k)
                    # Check if neighboring edge is also empty (for border edges)
                    if ok(io, jo, ko) and board[io][jo][ko] != 0:
                        continue  # Skip if neighbor edge is already owned
                    temp = copy.deepcopy(board)
                    if ok(io, jo, ko):
                        temp[i][j][k] = -1
                        temp[io][jo][ko] = -1
                        rcurr, bcurr = control(temp)
                        possDict[(i,j,k)] = (io, jo, ko)
                        if bcurr == blue_total +2:
                            poss1.append((i,j,k))
                        elif bcurr == blue_total + 1 and rcurr == red_total - 1:
                            poss2.append((i,j,k))
                        elif bcurr == blue_total + 1 and rcurr == red_total:
                            poss3.append((i,j,k))
                        else:
                            poss4.append((i,j,k))
                    else:
                        temp[i][j][k] = -1
                        rcurr, bcurr = control(temp)
                        if bcurr == blue_total + 1:
                            poss3.append((i,j,k))
                        else:
                            poss5.append((i,j,k))

    # Sort each priority list by hexagon number (i*5+j) then direction (k), HIGHEST first for blue
    poss1.sort(key=lambda x: (x[0]*5 + x[1], x[2]), reverse=True)
    poss2.sort(key=lambda x: (x[0]*5 + x[1], x[2]), reverse=True)
    poss3.sort(key=lambda x: (x[0]*5 + x[1], x[2]), reverse=True)
    poss4.sort(key=lambda x: (x[0]*5 + x[1], x[2]), reverse=True)
    poss5.sort(key=lambda x: (x[0]*5 + x[1], x[2]), reverse=True)

    total_possible = poss1 + poss2 + poss3 + poss4 + poss5
    if len(total_possible) == 0:
        return []
    if total_possible[0] in possDict:
        return [total_possible[0], possDict[total_possible[0]]]
    return [total_possible[0]]

for _ in range(f):
    red_list = feud_red()
    if len(red_list) > 0:
        ri, rj, rk = red_list[0]
        board[ri][rj][rk] = 1
        corresponding_side(ri, rj, rk)

    blue_list = feud_blue()
    if len(blue_list) > 0:
        bi, bj, bk = blue_list[0]
        board[bi][bj][bk] = -1
        corresponding_side(bi, bj, bk)
rcurr, bcurr = control(board)
#print(board)
print(rcurr)
print(bcurr)