age = int(input("Enter your age:"))

if age > 18 and age <= 30:
    print("Premium:5000")
elif age > 30 and age <= 45:
    print("Premium:7000")
elif age > 45 and age <= 60:
    print("Premium:10000")
else: 
    print("Not Eligible")
    