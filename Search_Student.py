def Search_Student(student_reg, student_name):
    if student_name in student_reg:
        print(f"Student {student_name} found in the records.")
        return True
    else:
        print(f"Student {student_name} not found in the records.")
        return False