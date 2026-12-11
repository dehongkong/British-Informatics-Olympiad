from collections import deque

"""
def bfs(n): #maps all possiblites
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
bfs(n)
print(len(possible))
# inital solution, time complexity problem. fails at 7 digits
"""
# optimised solution
def count(n):
    if n <= 9:
        return 0
    length = len(str(n))
    memo = {}
    def dp(pos, decreased, tight, prev, started):
        state = (pos, decreased, tight, prev, started)
        if state in memo:
            return memo[state]
        if pos == length:
            return 1 if decreased and started else 0
        max_digit = int(str(n)[pos]) if tight else 9
        result = 0
        for digit in range(0, max_digit + 1):
            if not started and digit == 0:
                result += dp(pos + 1, decreased, False, digit, False)
                continue
            if not started:
                result += dp(pos + 1, decreased, tight and (digit == max_digit), digit, True)
            else:
                if digit < prev:
                    if decreased:
                        continue
                    else:
                        result += dp(pos + 1, True, tight and (digit == max_digit), digit, True)
                else:
                    result += dp(pos + 1, decreased, tight and (digit == max_digit), digit, True)
        memo[state] = result
        return result
    return dp(0, False, True, 0, False)
n = int(input())
print(count(n))

#solution by Dehong 
#BIO q3a