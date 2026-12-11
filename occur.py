a = [2, 2, 1, 1, 2, 2, 2]
n = len(a)

for i in a:
    count = 0

    for j in a:
        if i == j:
            count = count + 1

    if count > n // 2:
        print("Majority element:", i)
        break
else:
    print("No majority element")