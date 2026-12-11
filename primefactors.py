number = int(input("Enter the number to find the largest prime factor: "))
temp = 2
while temp**2<=number:
  if number%temp==0:
    number//=temp
  temp+=1
print(number) 