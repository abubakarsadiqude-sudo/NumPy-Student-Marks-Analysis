import numpy as np

marks = np.array([
    [78, 85, 69, 90, 74],
    [45, 38, 52, 60, 48],
    [92, 95, 89, 97, 91],
    [55, 62, 35, 58, 50],
    [67, 71, 64, 75, 80],
    [33, 42, 39, 47, 36]
])


students = np.array(["Ali", "Sara", "Ahmed", "Ayesha", "Bilal", "Hina"])
subjects = np.array(["Math", "English", "Physics", "Computer", "Urdu"])

print("\n========== PART A: BASICS ==========\n")

print("\nShape:", marks.shape)
print("Size:", marks.size)
print("Ndim:", marks.ndim)
print("Data Type:", marks.dtype,"\n")

print("\nName : " , students[2])
print(subjects)
print(marks[2],"\n")

print("\n",students)
print(marks[2], " \n")

print("\n",students[0:3])
print(subjects[3:5])
print(marks[0:3,3:5],"\n")


total_marks=np.sum(marks , axis=1)
Percentage=(np.sum(marks , axis=1)/500)*100

print(students)
print(total_marks)
print(Percentage,"\n")

subject_average=np.mean(marks , axis=0 )
print(subjects)
print(subject_average,"\n")

toper_student_marks=np.max(total_marks)
toper_student=np.argmax(total_marks)
print("\nToper Student Name : " , students[toper_student] )
print("Marks " , toper_student_marks,"\n")

tough_subject_average=np.min(subject_average)
tough_subject=np.argmin(subject_average)
print("\n Most though subject : " ,subjects[tough_subject] )
print("Average : " , tough_subject_average , "\n")


greater_than_20 = marks[marks > 80]

print("Readings Greater Than 20:")
print(greater_than_20)
count = np.count_nonzero(marks > 80)

print("Total Readings Greater Than 80:", count)

pass_Student=np.all(marks>40 , axis=1)
print(pass_Student)


passed_all = np.all(marks >= 40, axis=1)
passed_students = students[passed_all]

print("\nPass Student:")
print(passed_students,"\n")

print("\n Fail Student.")
failed_students = students[np.any(marks < 40, axis=1)]
print(failed_students , "\n")


conditions=[
    Percentage>=80,
    Percentage>=60,
    Percentage>=40
]

choices = ["A", "B", "C"]

grades = np.select(conditions, choices, default="F")

print(students)
print("Percentage:", Percentage)
print("Grades:", grades)




total = np.sum(marks, axis=1)       

ranking = np.argsort(total)[::-1]

ranked_students = students[ranking]
ranked_total = total[ranking]

for rank, (name, t) in enumerate(zip(ranked_students, ranked_total), start=1):
    print(f"{rank}. {name}: {t}")
    
new_marks = marks.copy()                 

new_marks[new_marks < 40] += 5          
passed_now = students[np.all(new_marks >= 40, axis=1)]

print("New Marks:")
print(new_marks)
print("Ab pass students:", passed_now)