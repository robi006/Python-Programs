n = [10, 20, 30, 40, 50]

temp = n[0]
n[0] = n[-1]
n[-1] = temp

print(n)