from collections import deque

def comb(l, s): #finds all possible combinations of str without consideridering order
    poss = []
    if len(s) == l:
        return [s]
    q = deque()
    q.append(s)
    while q:
        curr = q.popleft()
        for i in range(l):
            if i not in curr:
                out = curr + [i]
                if len(out) == l:
                    poss.append(out)
                else:
                    q.append(out)
    return poss

def search(curr, count = 0, index = 0, val = -1): #finds the num of alphabetical letters
    if count == 3:
        return True
    if index == l:
        return False
    ans = False
    for i in range(index, l):
        if curr[i] > val:
            ans = ans or search(curr, count+1, i, curr[i])
    return ans


def filter(poss): #filters out not possible combinations
    count = 0
    for x in poss:
        if not search(x):
            count += 1
    return count

l, s = input().split()
l = int(l)
s = [ord(i) - 65 for i in s]

poss = comb(l, s)
ans = filter(poss)
print(ans)

# instead of counting permetations then filtering --> permutate the comb of 2 ascending and perm of 6 descending 