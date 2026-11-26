number = int(input("Enter the number of students in the class: "))
students_list = []
for _ in range(number):
    students = str(input("Enter names of student of the class: "))
    note1 = float(input("Enter the first not of student: "))
    note2 = float(input("Enter the second not  of student: "))
    note3 = float(input("Enter the theerd not of student: "))
    average_note= (note1 + note2 + note3)/3
    if students:
        students_list.append(students)
        students_list.append(round(average_note,2))
    else:
        break
print("The list ended, Take look in the file you creat")

with open("listofstudents.txt", "a") as f:
    f.write(str(students_list))

