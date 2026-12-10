from itertools import combinations

def onefuse(a):
    combination_dict[tuple([a])] = (0, a/2, a)
    return 

def twofuse(a, b): #finds the possible times 2 fuses combine to
    loop = [(tuple([a]), tuple([b])), (tuple([b]), tuple([a]))]
    temp = []
    totalposs = []
    for x, y in loop:
        #print(x,y)
        store1 = combination_dict[x]
        #print(combination_dict[y])
        null, i, j = combination_dict[y]
        for z in store1:
            if z == 0:
                continue
            #print(z,i,j)
            #print([0,i,j,z+j,z+i,j-z,z-i,(j-z)/2,i + (z-i)/2])
            temp.extend([0,i,j,z+j,z+i,j-z,z-i,(j-z)/2,i + (z-i)/2, j+(z-j)/2])
        #print(temp)
    for x in temp:
        if x not in totalposs and x >= 0:
            totalposs.append(x)
    combination_dict[(a,b)] = tuple(totalposs)
    return 

def threefuse(a,b,c): #combination of 3 fuses
    loop = [((a,b), tuple([c])), ((a,c), tuple([b])), ((b,c), tuple([a]))]
    temp = []
    totalposs = []
    for x, y in loop:
        store1 = combination_dict[x]
        null, i, j = combination_dict[y]
        for z in store1:
            if z == 0:
                continue
            temp.extend([0,i,j,z+j,z+i,j-z,z-i,(j-z)/2,i + (z-i)/2, j+(z-j)/2])
    for x in temp:
        if x not in totalposs and x >= 0:
            totalposs.append(x)
    combination_dict[(a,b,c)] = tuple(totalposs)
    return 

def fourfuse(a,b,c,d): #combination of 4 fuses
    loop = [((a,b,c), tuple([d])), ((a,b,d), tuple([c])), ((b,c,d), tuple([a])), ((a,c,d), tuple([b]))]
    temp = []
    totalposs = []
    for x, y in loop:
        store1 = combination_dict[x]
        null, i, j = combination_dict[y]
        for z in store1:
            if z == 0:
                continue
            temp.extend([0,i,j,z+j,z+i,j-z,z-i,(j-z)/2,i + (z-i)/2, j+(z-j)/2])
    for x in temp:
        if x not in totalposs and x >= 0:
            totalposs.append(x)
    combination_dict[(a,b,c,d)] = tuple(totalposs)
    return 

n = int(input())
fuses = list(map(int, input().split()))
combs = [()] 
combination_dict = {}
end_times = set()
for r in range(1, n+1):
    subset = list(combinations(fuses, r))
    combs.extend(subset)
#(combs)
for x in combs:
    #print(x)
    if len(x) == 0:
        continue
    elif len(x) == 1:
        onefuse(x[0])
    elif len(x) == 2:
        twofuse(x[0], x[1])
    elif len(x) == 3:
        #print(x)
        threefuse(x[0],x[1],x[2])
    else:
        fourfuse(x[0],x[1],x[2],x[3])
print(combination_dict)
print(len(combination_dict[combs[-1]]))
#print(combs)

#solution half correct 