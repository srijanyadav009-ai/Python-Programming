names = ["Aarav", "Diya", "Rohan", "Meera", "Kabir",
         "Isha", "Vivaan", "Anaya", "Arjun", "Sara"]
marks = [78, 92, 65, 88, 54, 71, 95, 60, 83, 47]

# Topper and lowest scorer
highest = max(marks)
lowest = min(marks)
topper = names[marks.index(highest)]
last = names[marks.index(lowest)]

# Class average
average = sum(marks) / len(marks)

# Students scoring above average
count_above = 0
for m in marks:
    if m > average:
        count_above += 1

print("Topper:", topper, "with", highest, "marks")
print("Lowest scorer:", last, "with", lowest, "marks")
print("Class average:", average)
print("Students above average:", count_above)
