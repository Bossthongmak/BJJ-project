# %% 
print('------------------------------')

# Import related modules

import student_record
# %%

# Business Logic

student_record.display_student_records(student_record.bjj_student_record)

print('------------------------------')

# %%

student_record.add_new_student(student_record.bjj_student_record)

print('------------------------------')

student_record.display_student_records(student_record.bjj_student_record)

print('------------------------------')


searched_student = student_record.find_student_by_name(student_record.bjj_student_record)
print('------------------------------')
print(f"STUDENT FOUND \nName: {searched_student['name']} \nAge: {searched_student['age']} \nBelt: {searched_student['belt']} \nStripes: {searched_student['stripes']}")
print('------------------------------')
# %%

