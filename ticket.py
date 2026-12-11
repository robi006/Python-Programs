age = int(input("Enter your age:"))

for i in range(1,60):
    if age < 5:
        print("free")
    if age >= 5 and age <= 12:
        print("50 Rupees")
    if age  >= 13 and age <= 59:
        print("100 Rupees")
    else:
        print("60 Rupees")