n = int(input("Enter a number: "))

even = 0
odd = 0

while n > 0:
    digit = n % 10

    if digit % 2 == 0:
        even = even + digit
    else:
        odd = odd + digit

    n = n // 10 

print("Sum of even digits:", even)
print("Sum of odd digits:", odd)
print("Total sum:", even + odd)