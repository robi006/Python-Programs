bill = int(input("Enter a number:"))

if bill > 10000:
    discount = bill * 20/100
elif bill > 5000:
    discount = bill * 10/100
elif bill >= 2000:
    discount = bill * 5/100
else:
    discount = 0
    print("No discount")

print("Discount =", discount)
print("Final Amount", bill - discount)