from collections import deque

def step1(n): #generates the start of the deck
    deck = []
    for i in range(n):
        deck.append(chr(i+65))
        deck.append(chr(i+65))
    return deck 

def step2(deck, n): #deck is split
    parta = deck[:n]
    partb = deck[n:]
    #print(parta, partb)
    return parta, partb

def step3(parta, partb): #step 3 parta top half, partb bottom half
    q = deque()
    while parta:
        curr1 = parta.pop(0)
        curr2 = partb.pop(0)
        q.append(curr2)
        q.append(curr1)
    return q
def step4(q,c): #top to bottom
    for i in range(c):
        curr = q.popleft()
        q.append(curr)
    return list(q)

def step5(deck, n, s, c): #repititions
    for i in range(s):
        parta, partb = step2(deck, n)
        #print(parta, partb)
        deck = step3(parta, partb)
        #print(deck)
        deck = step4(deck, c)
        #print(deck)
    return deck

def step6(deck):
    occur = set()
    a = deque()
    b = deque()
    for x in deck:
        if x not in occur:
            a.append(x)
            occur.add(x)
        else:
            b.append(x)
    return a,b

def encrypt(a,b, letter):
    #print(a,b,letter)
    while True:
        curr1 = a.popleft()
        curr2 = b.popleft()
        #print(letter, curr1, curr2)
        if curr1 == letter:
            a.append(curr1)
            b.append(curr2)
            return curr2, a, b
        else:
            a.append(curr1)
            b.append(curr2)
'''
def aftera(a):
    a = list(a)
    if len(a) %2 == 1:
        temp = a.pop(1)
        print('odd', a)
        a.insert(len(a)//2, temp)
    else:
        temp = a.pop(1)
        print('even', a)
        a.insert(len(a)//2 + 1, temp)
    return deque(a)

def afterb(b):
    temp = b.popleft()
    b.append(temp)
    b = list(b)
    if len(b) % 2 == 1:
        temp = b.pop(2)
        print("odd", b)
        b.insert(len(b)//2, temp)
    else:
        temp = b.pop(2)
        print('even', b)
        b.insert(len(b)//2 + 1, temp)
    return deque(b)
'''
def aftera(a):
    a = list(a)
    temp = a.pop(0)                 # move TOP card (not 2nd)
    a.insert((len(a)-1)//2, temp)   # lower middle
    return deque(a)

def afterb(b):
    b = deque(b)
    b.append(b.popleft())           # rotate top -> bottom
    b = list(b)
    temp = b.pop(1)                 # move 2nd card (not 3rd)
    b.insert((len(b)-1)//2, temp)   # lower middle
    return deque(b)

n,s,c,arr = input().split()
n = int(n)
s = int(s)
c = int(c)
deck = step1(n)
#print(deck)
deck = step5(deck,n,s,c)
a,b = step6(deck)
#print(a,b)
ans = ""
for letter in arr:
    curr, a,b = encrypt(a,b, letter)
    #print(a, b)
    a = aftera(a)
    b = afterb(b)
    #print(curr, a, b)
    ans += curr
print(ans)

#solution by Dehong
#BIO q2a