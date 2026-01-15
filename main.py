# Student Marks Analysis System

import csv

marks_list = []

with open("marks.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        marks_list.append(int(row["marks"]))

total_students = len(marks_list)
average_marks = sum(marks_list) / total_students
highest_marks = max(marks_list)
lowest_marks = min(marks_list)

pass_count = 0
fail_count = 0

for m in marks_list:
    if m >= 35:
        pass_count += 1
    else:
        fail_count += 1

print("Student Marks Analysis")
print("----------------------")
print("Total Students :", total_students)
print("Average Marks  :", average_marks)
print("Highest Marks  :", highest_marks)
print("Lowest Marks   :", lowest_marks)
print("Pass Count     :", pass_count)
print("Fail Count     :", fail_count)
