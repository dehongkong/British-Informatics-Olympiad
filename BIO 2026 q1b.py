test = []
for i in range(25): #1
    for j in range(25): #2
        for k in range(25): #3
            for l in range(25): #4
                for m in range(25): #5
                    for o in range(25): #6
                        for p in range(25): #7
                            for q in range(25): #8
                                for r in range(25): #9
                                    for s in range(25): 
                                        test.append([i,j,k,l,m,o,p,q,r,s])
print(test)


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
    if x == 209 and y == 217:
        print([chr(i+65) for i in s])
        break
    #print(x, y)
