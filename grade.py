sub1 = int(input())
sub2 = int(input())
sub3 = int(input())
sub4 = int(input())
sub5 = int(input())
total = sub1 + sub2 + sub3 + sub4 + sub5
print("Total",total)
avg = total/5

if avg >= 90 and avg < 100:
    print("Grade A")
elif avg >= 80 and avg < 90:
    print("Grade B")
elif avg >= 70 and avg < 80:
    print("Grade C")
elif avg >= 60 and avg < 70:
    print("Grade D")
elif avg >= 50 and avg < 60:
    print("Grade E")
else:
    print("Failed")
    
