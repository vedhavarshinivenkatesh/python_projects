
# Student Record Management using List, Tuple, Dictionary and CSV

import csv

# List of dictionaries
students = [
    {"RollNo": "101", "Name": "vedha", "Department": "CSE", "Mark": 90},
    {"RollNo": "102", "Name": "tharshini", "Department": "CSE", "Mark": 90},
    {"RollNo": "103", "Name": "thiru", "Department": "EEE", "Mark": 88}
]

# Tuple example: Fixed course details
course = ("Python", 4)
print("Course Tuple:", course)

# Write data into text file
with open("students.txt", "w") as file:
    for student in students:
        file.write(str(student) + "\n")

# Write data into CSV file
with open("students.csv", "w", newline="") as file:
    fields = ["RollNo", "Name", "Department", "Mark"]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(students)

# Read data from CSV file
print("\n--- Records from CSV ---")

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["RollNo"], row["Name"],
              row["Department"], row["Mark"])
