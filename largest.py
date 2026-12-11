a = int(input())
b = int(input())
c = int(input())

if a > b and a > c:
    print(a, "First is largest")
elif b > a and b > c:
    print(b, "Second is largest")
else:
    print(c, "Third is largest")