n = int(input("Enter a number: "))
temp = n
sum = 0

while temp > 0:
    rem = temp % 10
    fact = 1

    for i in range(1, rem + 1):
        fact = fact * i

    sum = sum + fact
    temp = temp // 10

if sum == n:
    print("ArmStrong Number")
else:
    print("Not a ArmStrong Number")