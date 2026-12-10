#full  mark solution

from collections import deque
import copy

def dfs(begin, end): #finds the num of moves
    visited = set()
    q = deque()
    q.append([begin, 0])
    visited.add(tuple(tuple(i) for i in begin))
    while q:
        #print(q)
        curr, count = q.popleft()
        for i in range(len(curr)):
            for j in range(i+1, len(curr)):
                ccurr = copy.deepcopy(curr)
                dcurr = copy.deepcopy(curr)
                if len(curr[i]) == len(curr[j]) == 0:
                    continue
                if len(curr[i]) == 0:
                    temp = ccurr[j].pop()
                    ccurr[i].append(temp)
                    tcurr = tuple(tuple(i) for i in ccurr)
                    if tcurr not in visited:
                        if ccurr == end:
                            return count+1
                        visited.add(tcurr)
                        q.append([ccurr, count+1])
                elif len(curr[j]) == 0:
                    temp = ccurr[i].pop()
                    ccurr[j].append(temp)
                    tcurr = tuple(tuple(i) for i in ccurr)
                    if tcurr not in visited:
                        if ccurr == end:
                            return count+1
                        visited.add(tcurr)
                        q.append([ccurr, count+1])
                else:
                    temp = ccurr[j].pop()
                    ccurr[i].append(temp)
                    tcurr = tuple(tuple(i) for i in ccurr)
                    if tcurr not in visited:
                        if ccurr == end:
                            return count+1
                        visited.add(tcurr)
                        q.append([ccurr, count+1])
                    temp = dcurr[i].pop()
                    dcurr[j].append(temp)
                    tcurr = tuple(tuple(i) for i in dcurr)
                    if tcurr not in visited:
                        if dcurr == end:
                            return count+1
                        visited.add(tcurr)
                        q.append([dcurr, count+1])

begin_temp = input().split()
end_temp = input().split()
begin = []
end = []
for i in range(len(begin_temp)):
    if begin_temp[i] == "0":
        begin.append([])
    else:
        begin.append(list(begin_temp[i]))
    if end_temp[i] == "0":
        end.append([])
    else:
        end.append(list(end_temp[i]))
ans = dfs(begin, end)
if ans is None:
    print(0)
else:
    print(ans)