n = [1,2,3,3,4]
m = [2,2,2,4,5]

p = []

for i in n:
    if i in m:
        p.append(i)

print("Intersection:", p)