# data structure: list of dictionaries.

# bjj_student_record.append({"name": "sham", "age": 34, "belt": "black", "stripes": 2})
# bjj_student_record.append({"name": "puma", "age": 28, "belt": "brown", "stripes": 0})
# bjj_student_record.append({"name": "indio", "age": 26, "belt": "purple", "stripes": 1})
# bjj_student_record.append({"name": "nong", "age": 24, "belt": "blue", "stripes": 0})
# bjj_student_record.append({"name": "boss", "age": 34, "belt": "white","stripes": 4})

import student_record

student_record.display_student_records(student_record.bjj_student_record)

print('------------------------------')

print('NEW STUDENT ENTRY')
# student_record.add_new_student(student_record.bjj_student_record)

print('------------------------------')

student_record.display_student_records(student_record.bjj_student_record)

print('------------------------------')


searched_student = student_record.find_student_by_name()
print('------------------------------')
print(f"STUDENT FOUND \nName: {searched_student['name']} \nAge: {searched_student['age']} \nBelt: {searched_student['belt']} \nStripes: {searched_student['stripes']}")
print('------------------------------')

student_record.update_student(35, "black", 3)

print('------------------------------')

student_record.display_student_records(student_record.bjj_student_record)

print('------------------------------')

# student_record.promote_student(student_record.bjj_student_record)