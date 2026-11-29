
bjj_student_record = []

bjj_student_record.append({"name": "Sham", "age": 34, "belt": "Black", 
                           "stripes": 2, "promotion_readiness": False})
bjj_student_record.append({"name": "Puma", "age": 28, "belt": "Brown", 
                           "stripes": 0, "promotion_readiness": True})
bjj_student_record.append({"name": "Indio", "age": 26, "belt": "Purple", 
                           "stripes": 1, "promotion_readiness": False})
bjj_student_record.append({"name": "Nong", "age": 24, "belt": "Blue", 
                           "stripes": 0, "promotion_readiness": False})
bjj_student_record.append({"name": "Boss", "age": 34, "belt": "White", 
                           "stripes": 4, "promotion_readiness": False})

print(bjj_student_record[2])

bjj_student_record[1]["belt"] = "Black"
bjj_student_record[1]["stripes"] = 1
print(bjj_student_record[1])

def display_student_records(bjj_student_record):
    for index, student in enumerate(bjj_student_record, start=1):
        print(f"{index}: {student['name']} - {student['belt']} - {student['stripes']}")