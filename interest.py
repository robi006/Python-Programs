amount = int(input())

if amount > 500000:
    interest = amount * 8/100
elif amount > 200000 and amount <= 500000:
    interest = amount * 6/100
elif amount > 50000 and amount < 200000:
    interest = amount * 4/100
elif amount < 50000:
    interest = amount * 2/100
else:
    interest = 0
    print("Without Interest")

print("Interest:",interest)