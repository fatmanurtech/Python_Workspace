# Exercise 3
student = "  2026-FATMANUR-CETIN-CENG-0042  " 
print(len(student))
student = student[2:31]
print(len(student))
print(student)
enrollment_year = student[:4]
print(enrollment_year)
first_name = student[5:13]
print(first_name)
last_name = student[14:19]
print(last_name)
department = student[-9:-5]
print(student[-9:-5])
student_number = student[-4:]
print(student[-4:])
first_name = first_name[:1].upper() + first_name[1:].lower()
last_name = last_name[:1].upper() + last_name[1:].lower()
full_name = '{} {}'.format(first_name, last_name)
print(full_name)
initials = first_name[:1].upper() + last_name[:1].upper()
print(initials)
computer_engineering = department == 'CENG'
print(computer_engineering)
leading_zeros = 2 # haven't learned how to calculate this yet.
print('STUDENT INFORMATION' '\nFull Name: {} \nEnrollment Year: {} \nDepartment: {} \nStudent Number: {} \nInitials: {} \nComputer Engineering: {} \nLeading Zeros: {}' .format(full_name, enrollment_year, department, student_number, initials, computer_engineering, leading_zeros))

