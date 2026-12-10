from collections import deque

def dfs(n): #maps all possiblites
    if n <= 9:
        return 
    length = len(str(n))
    q = deque()
    q.append([None, 0])
    while q:
        #print(q)
        curr, count = q.popleft()
        if curr is None:
            for i in range(1,10):
                curr = str(i)
                q.append([curr, count])
            continue
        elif len(curr) == length:
            if int(curr) <= n:
                if count == 1:
                    possible.add(curr)
            continue
        if count == 0:
            for i in range(int(curr[-1]) - 1, -1, -1):
                q.append([curr+str(i), 1])
            for i in range(int(curr[-1]), 10):
                q.append([curr+str(i), count])
        else:
            possible.add(curr)
            for i in range(int(curr[-1]), 10):
                q.append([curr+str(i), count])
    return
n = int(input())
possible = set()
dfs(n)
print(len(possible))