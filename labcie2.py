import sys

if len(sys.argv) == 5:
    student_name = sys.argv[1]
    student_usn = sys.argv[2]
    student_department = sys.argv[3]
    student_semester = sys.argv[4]
else:
    student_name = "Anusha"
    student_usn = "286"
    student_department = "bca"
    student_semester = "3rd sem"

print("\nStudent Profile Card\n")
print("Student Name:", student_name)
print("Student USN:", student_usn)
print("Student Department:", student_department)
print("Student Semester:", student_semester)