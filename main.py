# Next objective:
                # 
                # Multiple Promotion; More than one stripes.

# %% 
print('------------------------------')

# Import related modules

import student_record
# %%

# Business Logic

student_record.display_student_records(student_record.bjj_student_record)

print('------------------------------')

# %%

# student_record.add_new_student(student_record.bjj_student_record)

print('------------------------------')

student_record.display_student_records(student_record.bjj_student_record)

print('------------------------------')


searched_student = student_record.find_student_by_name(student_record.bjj_student_record)

print(f"Found student: {searched_student}")

# %%

