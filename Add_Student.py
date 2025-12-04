#module2 with name Add_Student.py
def Add_Student(student_reg, student_name):
    student_reg.append(student_name)
    print(f"Student {student_name} has been added successfully.")
    return student_reg