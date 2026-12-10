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
"""
# ============ OPTIMIZED SOLUTION ============
def count_permutations_without_lis3(length, fixed_positions):
    #Count permutations of 0..length-1 where fixed_positions are in their spots
    #and there's no increasing subsequence of length 3
    #Uses DP: dp[mask][last1][last2] = count of valid partial permutations
    memo = {}

    def dp(used_mask, prev1, prev2, pos):
        # used_mask: bitmask of which numbers are used
        # prev1: second-to-last number placed (-1 if none)
        # prev2: last number placed (-1 if none)
        # pos: current position we're filling

        if pos == length:
            return 1

        # Check if this position is fixed
        if pos < len(fixed_positions):
            num = fixed_positions[pos]
            if used_mask & (1 << num):
                return 0  # number already used

            # Check if adding this creates LIS of length 3
            if prev1 != -1 and prev2 != -1:
                if prev1 < prev2 < num:
                    return 0  # creates increasing subsequence of 3

            new_mask = used_mask | (1 << num)
            return dp(new_mask, prev2, num, pos + 1)

        state = (used_mask, prev1, prev2, pos)
        if state in memo:
            return memo[state]

        total = 0
        for num in range(length):
            if used_mask & (1 << num):
                continue  # already used

            # Check if adding this number creates LIS of length 3
            if prev1 != -1 and prev2 != -1:
                if prev1 < prev2 < num:
                    continue  # would create increasing subsequence

            new_mask = used_mask | (1 << num)
            total += dp(new_mask, prev2, num, pos + 1)

        memo[state] = total
        return total

    return dp(0, -1, -1, 0)
"""
# ============ MAIN CODE ============
l, s = input().split()
l = int(l)
s = [ord(i) - 65 for i in s]

# Use optimized solution for large inputs
#if l > 10:
#    ans = count_permutations_without_lis3(l, s)
#    print(ans)
#else:
    # Original solution for small inputs
poss = comb(l, s)
ans = filter(poss)
print(ans)

# instead of counting permetations then filtering --> permutate the comb of 2 ascending and perm of 6 descending 