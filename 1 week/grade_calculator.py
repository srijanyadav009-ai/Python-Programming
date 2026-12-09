subjects = 5
total = 0

for i in range(1, subjects + 1):
    marks = float(input(f"Enter marks for subject {i} (out of 100): "))
    total += marks

percentage = total / subjects

if percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

print("Total marks:", total, "out of", subjects * 100)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
