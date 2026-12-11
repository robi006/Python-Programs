balance = int(input("Enter account balance: "))
amount = int(input("Enter withdrawal amount: "))

if balance >= amount and amount > 0:
    print("Withdrawal Successful")
else:
    print("Withdrawal Failed")