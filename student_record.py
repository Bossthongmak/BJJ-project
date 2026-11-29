
import inputvalidator

bjj_student_record = []

bjj_student_record.append({"name": "sham", "age": 34, "belt": "black", "stripes": 2})
bjj_student_record.append({"name": "puma", "age": 28, "belt": "brown", "stripes": 0})
bjj_student_record.append({"name": "indio", "age": 26, "belt": "purple", "stripes": 1})
bjj_student_record.append({"name": "nong", "age": 24, "belt": "blue", "stripes": 0})
bjj_student_record.append({"name": "boss", "age": 34, "belt": "white","stripes": 4})

print(bjj_student_record[2])

bjj_student_record[1]["belt"] = "black"
bjj_student_record[1]["stripes"] = 1
print(bjj_student_record[1])

def display_student_records(bjj_student_record):
    for index, student in enumerate(bjj_student_record, start=1):
        print(f"{index}: {student['name']} - {student['belt']} - {student['stripes']}")

def add_new_student(bjj_student_record):

    name = inputvalidator.get_name("Enter the student's name: ")
    age = inputvalidator.get_age("Enter the student's age: ")
    belt = inputvalidator.get_belt_level("Enter the student's belt level: ")
    stripes = inputvalidator.get_stripe_level("Enter the student's stripe level: ")

    new_student = {
        "name": name,
        "age": age,
        "belt": belt,
        "stripes": stripes
    }
    bjj_student_record.append(new_student)

def find_student_by_name(bjj_student_record):

    name = inputvalidator.get_name("Enter the student's name to search: ")

    for student in bjj_student_record:
        if student["name"].lower() == name.lower():
            return student
    return None
