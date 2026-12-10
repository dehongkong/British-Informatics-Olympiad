from collections import deque

def dfs():
    q = deque([[[],0]])
    while q:
        #print(q)
        curr, dup = q.popleft()
        if dup > b:
            continue
        if len(curr) == c:
            poss.append(curr)
            continue
        for i in range(a):
            temp = dup
            if temp > 0:
                #print(curr, temp)
                if curr[-1] == i:
                    temp += 1
                else:
                    temp = 1
            else:
                temp = 1
            q.append([curr+[i], temp])
    return

a,b,c = map(int, input().split())
n = int(input()) -1

poss = []
dfs()
#print(poss)
ans = poss[n]
ans = [chr(i+65) for i in ans]
print("".join(ans))