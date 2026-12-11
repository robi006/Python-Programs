n = 7 
a = [1,2,3,4,5,7]

total = n * (n + 1) // 2
sum_list = 0

for i in a:
    sum_list += i

missing = total - sum_list
print("Missing Number is:",missing)