n = aabbbccdab
a = list(map(int, input().split()))

b = []

for i in range(n):
    if i == 0 or a[i] != a[i-1]:
        b.append(a[i])

print(*b) 