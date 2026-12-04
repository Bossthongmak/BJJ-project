
import belt_data
import inputvalidator

# OG students to initialize the student record list. Each student is represented as a dictionary 
# with keys for name, age, belt, and stripes.

# Function to display the student records in a formatted manner. It takes the list of student records 
# as input and prints each student's details.

def display_student_records(bjj_student_roster):
    for index, student in enumerate(bjj_student_roster, start=1):
        print(f"{index}: {student['name']} - {student['age']} - {student['belt']} - {student['stripes']}")

# Function to add a new student to the student record. It prompts the user for the student's name, age, 
# belt level, and stripe level, and appends the new student to the list.

def add_new_student(bjj_student_roster):
    while True:
        name = inputvalidator.get_name("Enter new student's name: ")
        for student in bjj_student_roster:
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
    bjj_student_roster.append(new_student)
    print(f"Student {name} added successfully.")

# Function to find a student by name in the student record. It prompts the user for the student's name 
# and searches the list for a matching student. If found, it returns the student's record; otherwise, 
# the function continues to prompt the user until a valid student is found.

def find_student_by_name(bjj_student_roster):

    while True:

        name = inputvalidator.get_name("Enter the student's name to search: ")

        for student in bjj_student_roster:
            if student["name"].lower() == name.lower():
                print(
                    "STUDENT FOUND\n"
                    f"Name: {student['name']}\n"
                    f"Age: {student['age']}\n"
                    f"Belt: {student['belt']}\n"
                    f"Stripes: {student['stripes']}")
                return student
            
        print("Student not found. Please try again.")

# Function to update a student's record in the student roster. It prompts the user for the student's name,
# and if the student is found, it allows the user to update the student's age, belt level, and stripe level. 
# If the student is not found, it continues to prompt the user until a valid student is found.

def update_student(bjj_student_roster):

    while True:

        student_to_update = inputvalidator.get_name("Enter the student's name to update: ")

        for student in bjj_student_roster:
            if student["name"].lower() == student_to_update.lower():
                student['age'] = inputvalidator.get_age("Enter the student's new age: ")
                student['belt'] = inputvalidator.get_belt_level("Enter the student's new belt level: ")
                student['stripes'] = inputvalidator.get_stripe_level("Enter the student's new stripe level: ")
                print(f"Student {student_to_update} updated successfully.")
                return
                    
        print("Student not found. Please try again.")


def promote_student(bjj_student_roster):

    while True:

        student_to_promote = inputvalidator.get_name("Enter the student's name to promote: ")

        for student in bjj_student_roster:
            if student["name"].lower() == student_to_promote.lower():
                print(f"Current belt: {student['belt']}, Current stripes: {student['stripes']}")
                if belt_data.belt_tier[student['belt']] == max(belt_data.belt_tier.values()):
                    print("Already at the highest belt!")
                    return
                
                else:
                    if student['stripes'] < belt_data.MAX_STRIPE:
                        student['stripes'] += 1
                        print(f"congratulations on {student['stripes']} stripes {student['belt']} belt!")
                        return
                    else:
                        student['stripes'] = 0
                        student_new_belt_tier = belt_data.belt_tier[student['belt']] + 1
                        student['belt'] = belt_data.belt_tier_to_color[student_new_belt_tier]
                        print(f"congratulations on your new {student['belt']} belt!")
                        return
                    
        print("Student not found. Please try again.")
        
            
        

      

