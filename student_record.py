
import belt_data
import inputvalidator

# OG students to initialize the student record list. Each student is represented as a dictionary 
# with keys for name, age, belt, and stripes.

bjj_student_record = []

bjj_student_record.append({"name": "sham", "age": 34, "belt": "black", "stripes": 2})
bjj_student_record.append({"name": "puma", "age": 28, "belt": "brown", "stripes": 0})
bjj_student_record.append({"name": "indio", "age": 26, "belt": "purple", "stripes": 1})
bjj_student_record.append({"name": "nong", "age": 24, "belt": "blue", "stripes": 0})
bjj_student_record.append({"name": "boss", "age": 34, "belt": "white","stripes": 4})

# Function to display the student records in a formatted manner. It takes the list of student records 
# as input and prints each student's details.

def display_student_records(bjj_student_record):
    for index, student in enumerate(bjj_student_record, start=1):
        print(f"{index}: {student['name']} - {student['belt']} - {student['stripes']}")

# Function to add a new student to the student record. It prompts the user for the student's name, age, 
# belt level, and stripe level, and appends the new student to the list.

def add_new_student(bjj_student_record):

    while True:
        name = inputvalidator.get_name("Enter the student's name: ")
        for student in bjj_student_record:
                    if student["name"].lower() == name.lower():
                        print("Student already exists. Please enter a different name.")
                        break
        else:
            break
        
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

# Function to find a student by name in the student record. It prompts the user for the student's name 
# and searches the list for a matching student. If found, it returns the student's record; otherwise, 
# the function continues to prompt the user until a valid student is found.

def find_student_by_name(bjj_student_record):

    while True:

        name = inputvalidator.get_name("Enter the student's name to search: ")

        for student in bjj_student_record:
            if student["name"].lower() == name.lower():
                return student
        print("Student not found. Please try again.")

def promote_student(bjj_student_record):

    print("PROMOTE STUDENT")

    student_to_promote = find_student_by_name(bjj_student_record)
                
    print(f"Promoting {student_to_promote['name']} from {student_to_promote['belt']} with {student_to_promote['stripes']} stripes.")
    if student_to_promote['belt'] == max(belt_data.belt_tier.values()):
            print("Already at the highest belt!")
    else:
        if student_to_promote['stripes'] < belt_data.MAX_STRIPE:
            student_to_promote['stripes'] += 1
            print(f"congratulations on {student_to_promote['stripes']} stripes {student_to_promote['belt']} belt!")

        else:
            student_to_promote_new_belt_tier = belt_data.belt_tier[student_to_promote['belt']] +1
            print(f"new belt tier: {student_to_promote_new_belt_tier}")
            student_to_promote['belt'] = belt_data.belt_tier_to_color[student_to_promote_new_belt_tier]
            print(f"congratulations on your new {student_to_promote['belt']} belt!")



            # student_to_promote['belt'] = belt_data.belt_tier_inverted
            # student_to_promote['belt'] += 1
            # student_to_promote['stripes'] = 0
            # print(f"congratulations on your new {belt_data.belt_tier_inverted[student_to_promote['belt']]} belt!") 

            

