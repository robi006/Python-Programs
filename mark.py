marks = [45, 67, 89, 78, 56, 92, 73, 85]

grades = ["Distinction" if m > 75 else "Pass" for m in marks]

print("Marks\tGrade")
for m, g in zip(marks, grades):
    print(m, "\t", g)