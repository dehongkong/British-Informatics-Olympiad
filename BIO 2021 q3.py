from collections import deque

def add(perm):
    perm.append(chr(65 + len(perm)))
    return perm

def swap(perm):
    #print(perm)
    perm[0], perm[1] = perm[1], perm[0] 
    return perm

def rotate(perm):
    temp = perm.pop(0)
    perm.append(temp)
    return perm

def dfs(begin):
    visited = set()
    q = deque(begin)
    while q:
        #print(q)
        temp, count = q.popleft()
        temp = list(temp)
        org1 = temp.copy()
        org2 = temp.copy()
        org3 = temp.copy()
        if temp == b:
            return count
        if len(temp) < length:
            out1 = tuple(add(org1))
            #print(1, out1)
            #print(visited)
            if out1 not in visited:
                visited.add(out1)
                q.append([out1, count+1])
        if len(temp) <= 1:
            #print(q)
            continue
        out2 = tuple(swap(org2))
        if out2 not in visited:
            visited.add(out2)
            q.append([out2, count+1])
        out3 = tuple(rotate(org3))
        if out3 not in visited:
            visited.add(out3)
            q.append([out3, count+1])
        #print(q)
    return "UwU"

b = list(input())
length = len(b)
begin = [[(), 0]]
print(dfs(begin))