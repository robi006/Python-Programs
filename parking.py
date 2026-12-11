hours = int(input("Enter parking hours: "))

if hours <= 2:
    fee = hours * 30

elif hours <= 5:
    fee = hours * 50

elif hours > 5:
    fee = hours * 40
else:
    print("No fees")

print("Total Parking Fee:", fee)