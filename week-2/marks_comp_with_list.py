# Store the names and marks of 10 students in lists and print the topper, the lowest scorer, the class average and how many students scored above average

names = ["Amit", "Priya", "Rahul", "Sneha", "Vikram", "Anjali", "Rohan", "Pooja", "Karan", "Neha"]
marks = [78, 92, 65, 88, 54, 95, 71, 83, 60, 84]

# Find highest (topper) and lowest scorer

highest_mark = max(marks)
lowest_mark = min(marks)

topper = names[marks.index(highest_mark)]
lowest = names[marks.index(lowest_mark)]

# Calculate class average

average = sum(marks) / len(marks)

# Count students scoring above average

above_avg_count = 0
for m in marks:
    if m > average:
        avgcount += 1

print("Topper:", topper, "with", highest_mark, "marks")
print("Lowest Scorer:", lowest, "with", lowest_mark, "marks")
print("Class Average:", average)
print("Students scoring above average:", avgcount)