t = (10, 20, 30, 40, 50)
result = []
i = 0

while i < 5:
    if i + 1 < 5:
        result = result + [(t[i], t[i+1])]
    else:
        result = result + [(t[i],)]

    i += 2

print(result)