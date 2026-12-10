s = [ord(i) - 65 for i in input()]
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
print(x, y)

#tested 
#
#Solution by Dehong
#BIO q1a