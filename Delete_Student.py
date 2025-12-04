def Delete_Student(student_reg, student_name):
    if student_name in student_reg:
        student_reg.remove(student_name)
        print(f"Student {student_name} has been deleted successfully.")
    else:
        print(f"Student {student_name} not found in the records.")
    return student_reg