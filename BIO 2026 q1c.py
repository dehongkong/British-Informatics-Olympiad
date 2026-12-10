test = []
for i in range(25): #1
    for j in range(25): #2
        for k in range(25): #3
            for l in range(25): #4
                for m in range(25): #5
                    test.append([i,j,k,l,m])
#print(test)
def check(arr):
    x,y = arr
    a = set(possible[(x,y)])
    if (x+1,y) in possible:
        b = set(possible[(x+1, y)])
        if len(a & b) == 0:
            return True
    if (x-1,y) in possible:
        b = set(possible[(x-1, y)])
        if len(a & b) == 0:
            return True
    if (x,y+1) in possible:
        b = set(possible[(x, y+1)])
        if len(a & b) == 0:
            return True
    if (x,y-1) in possible:
        b = set(possible[(x, y-1)])
        if len(a & b) == 0:
            return True
    return False

possible = {}
for s in test:
    x,y = 1, 0 # coordinates from top-left for ease
    tlength = 5 ** (len(s) - 1)
    for i in range(len(s)):
        xcount = tlength * (s[i] % 5)
        ycount = tlength * (s[i] // 5)
        #print(xcount, ycount)
        x += xcount
        y += ycount
        tlength //= 5
    y = 5**(len(s)) - y
    possible[(x,y)] = s
    #print(x,y)

# second pass: every square must be in 'possible' before any neighbour is checked
count = 0
for coord in possible:
    if check(coord):
        count += 1
print(count)

#tested
#answer 35176
#Solution by Dehong
#BIO q1c
