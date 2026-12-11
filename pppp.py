t = (10, 25, 40, 55, 70)
target = 12

closest = t[0]
diff = closest - target

if diff < 0:
    diff = -diff

for i in t:
    d = i - target

    if d < 0:
        d = -d

    if d < diff:
        diff = d
        closest = i

print(closest)