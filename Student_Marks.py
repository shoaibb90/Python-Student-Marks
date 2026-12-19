# Dictionary storing marks of five students

students = {
    "Aman": 85,
    "Rahul": 72,
    "Shoaib": 95,
    "Arjun": 68,
    "Sameer": 90
}

# Calculate average
average = sum(students.values()) / len(students)

# Find highest and lowest marks
highest = max(students.values())
lowest = min(students.values())

# Display results
print("Student Marks:", students)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)