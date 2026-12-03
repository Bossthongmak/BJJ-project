# data structure: list of dictionaries.

# bjj_student_record.append({"name": "sham", "age": 34, "belt": "black", "stripes": 2})
# bjj_student_record.append({"name": "puma", "age": 28, "belt": "brown", "stripes": 0})
# bjj_student_record.append({"name": "indio", "age": 26, "belt": "purple", "stripes": 1})
# bjj_student_record.append({"name": "nong", "age": 24, "belt": "blue", "stripes": 0})
# bjj_student_record.append({"name": "boss", "age": 34, "belt": "white","stripes": 4})
# %%

import student_record

student_record.display_student_records()
print('------------------------------')

student_record.add_new_student()
print('------------------------------')

student_record.display_student_records()
print('------------------------------')

student_record.find_student_by_name()
print('------------------------------')
# %%
student_record.update_student()
print('------------------------------')

student_record.display_student_records()
print('------------------------------')
# %%
student_record.display_student_records()
print('------------------------------')
# %%
student_record.promote_student()
print('------------------------------')

student_record.display_student_records()
print('------------------------------')
# %%
