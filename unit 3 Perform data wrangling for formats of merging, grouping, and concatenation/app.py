import pandas as pd

# Load Excel data
# courses = pd.read_excel(r"C:\Users\91853\Desktop\fds problem statement\unit 3 Perform data wrangling for formats of merging, grouping, and concatenation\courses.xlsx")
# marks = pd.read_excel(r"C:\Users\91853\Desktop\fds problem statement\unit 3 Perform data wrangling for formats of merging, grouping, and concatenation\marks.xlsx")
# students = pd.read_excel(r"C:\Users\91853\Desktop\fds problem statement\unit 3 Perform data wrangling for formats of merging, grouping, and concatenation\students.xlsx")

courses = pd.DataFrame({
    "CourseID": [1, 2, 3],
    "CourseName": ["Math", "Science", "History"]
})

marks = pd.DataFrame({
    "StudID": [201, 202, 203, 204, 205],
    "Marks": [85, 90, 78, 88, 92]
})

students = pd.DataFrame({
    "StudID": [201, 202, 203, 204, 205],
    "Name": ["Anita", "Ravi", "Kiran", "Sita", "Vijay"],
    "CourseID": [1, 2, 1, 3, 2]
})


print("\nCourses:\n", courses)
print("\nMarks:\n", marks)
print("\nStudents:\n", students)

# ------------------------------
# 1) MERGING
# ------------------------------

# Students + Courses
stud_course = pd.merge(students, courses, on='CourseID', how='inner')
print("\nMerged (Students + Courses):\n", stud_course, "\n")

# Students + Marks
stud_marks = pd.merge(students, marks, on='StudID', how='inner')
print("\nMerged (Students + Marks):\n", stud_marks, "\n")

# Students + Courses + Marks
full_data = pd.merge(stud_course, marks, on='StudID', how='inner')
print("Merged All (Students + Courses + Marks):\n", full_data, "\n")

# ------------------------------
# 2) GROUPING / AGGREGATION
# ------------------------------

# Average marks by course
avg_marks_course = full_data.groupby('CourseName')['Marks'].mean().reset_index(name='marksmean')
print("Average Marks by Course:\n", avg_marks_course, "\n")

# Count of students in each course
stud_count = full_data.groupby('CourseName')['StudID'].count().reset_index(name='StudentCount')
print("Student Count by Course:\n", stud_count, "\n")

# ------------------------------
# 3) CONCATENATION
# ------------------------------

# Row-wise concatenation
stud_part1 = students.iloc[:3]
stud_part2 = students.iloc[3:]

concat_rows = pd.concat([stud_part1, stud_part2], axis=0)
print("Concatenated Row-wise:\n", concat_rows, "\n")

# Column-wise concatenation (with attendance data)
extra_info = pd.DataFrame({
    'StudID': [201, 202, 203, 204, 205],
    'Attendance': [95, 88, 90, 85, 92]
})

concat_cols = pd.concat([
    students.set_index('StudID'),
    extra_info.set_index('StudID')
], axis=1).reset_index()

print("Concatenated Column-wise:\n", concat_cols, "\n")
