import pandas as pd

courses=pd.DataFrame({
    'course':['Math','Science','Marathi'],
    'course_id':[1,2,3]
})

marks=pd.DataFrame({
    'student_id':[101,102,103,104,105],
    'marks':[89,67,70,98,70]
})

student=pd.DataFrame({
    'student_id':[101,102,103,104,105],
    'student_name':['om','ram','sham','sita','yash'],
    'course_id':[1,2,3,3,1]
})

print("course :\n",courses)
print("\n marks :\n",marks)
print("\n student :\n",student)


# (1)merge

#courses+student

stud_course=pd.merge(student,courses,on='course_id',how='inner') 
print("\n merge student course :\n",stud_course)

# student+marks
stud_marks=pd.merge(student,marks,on='student_id',how='inner')
print("\n merge student marks :\n",stud_marks)

# student+marks
full_data=pd.merge(stud_marks,courses,on='course_id',how='inner')
print("\n merge student marks and course :\n",full_data)

# (2)grouping

avg_marks_course=full_data.groupby('course')['marks'].mean().reset_index(name='marks mean')
print("\n average marks of course:\n",avg_marks_course)

stud_count_by_course=full_data.groupby('course')['student_id'].count().reset_index(name="count of student")
print("\n count of student as per course :\n",stud_count_by_course)

# (3)concatination

stud_part_1=student.iloc[:3]
stud_part_2=student.iloc[3:]

print("\n student part 1:\n",stud_part_1)
print("\n student part 2:\n",stud_part_2)

student_concat=pd.concat([stud_part_1,stud_part_2],axis=0)