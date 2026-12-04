"""
float_example = 0.5

print(float_example**2)
"""
# %%
import belt_data
import json
import inputvalidator

belt_tier = {
    1: "white",
    2: "blue",
    3: "purple",
    4: "brown",
    5: "black"
}

print(belt_tier[1])

# %%
for i in range(1,3):
    print(f"Iteration {i}")
# %%

belt_tier_number_list = []
belt_tier_rank_list = []
for i in range(1,6):
    belt_tier_number_list.append(i)
    belt_tier_rank_list.append(belt_tier[i])

print(belt_tier_number_list)
print(belt_tier_rank_list)
# %%
for i in range(1,6):
    print(f"{i} - {belt_tier[i]}")
# %%
list_of_list_test = []
for i in range(0,2):
    for j in range(0,2):
        list_of_list_test.append([i, j])

print(list_of_list_test)

# %%
belt_tier_number_and_rank_list = []
for i in range(1,6):
    belt_tier_number_and_rank_list.append([i,belt_tier[i]])    

print   (belt_tier_number_and_rank_list)
# %%
list_of_list_test[0] = [0,0]
print(list_of_list_test)
list_of_list_test[0][1] = 5
print(list_of_list_test)
list_of_list_test[0] = [9,9]
print(list_of_list_test)
list_of_list_test[0] = 'Whatever'
print(list_of_list_test)

# %%
bjj_student_record = []
bjj_student_record.append({"name": "Sham", "age": 34, "belt": "Black", "stripes": 2})
bjj_student_record.append({"name": "Puma", "age": 28, "belt": "Brown", "stripes": 0})
bjj_student_record.append({"name": "Indio", "age": 26, "belt": "Purple", "stripes": 1})
bjj_student_record.append({"name": "Nong", "age": 24, "belt": "Blue", "stripes": 0})
bjj_student_record.append({"name": "Boss", "age": 34, "belt": "White", "stripes": 4})

print(bjj_student_record)
print(bjj_student_record[2])

print(bjj_student_record[4]["name"])

bjj_student_record[1]["belt"] = "Black"
bjj_student_record[1]["stripes"] = 1
print(bjj_student_record[1])

for index, student in enumerate(bjj_student_record, start=1):
    print(f"{index}: {student['name']} - {student['belt']} - {student['stripes']}")    
# %%

for student in bjj_student_record:
    print(student["name"])
for student in bjj_student_record:
    print(student["age"])
for student in bjj_student_record:
    print(student["belt"])
for student in bjj_student_record:
    print(student["stripes"])

# %%
none_test = None
if none_test is None:
    print("none_test is None")
# %%

fruits = [{"name": "apple"}, {"name": "banana"}, {"name": "cherry"}, {"name": "banana"}]
print(fruits.index({"name": "cherry"}))
print(fruits.index({"name": "cherry"}))
print(bjj_student_record[0].keys())
# %%
# %%
MAX_STRIPE = 4

belt_tier = {
        "white": 1,
        "blue": 2,
        "purple": 3,
        "brown": 4,
        "black": 5,
        "coral": 6
    }

belt_tier_to_color = {
        value: key for key, value in belt_tier.items()
    }
user_input = "WHITE"
check = 0
if user_input.lower() in belt_tier:
    check = 1
print(check)
print(belt_tier)
print(max(belt_tier.values()))
# %%
bjj_student_record = []

bjj_student_record.append({"name": "sham", "age": 34, "belt": "black", "stripes": 2})
bjj_student_record.append({"name": "puma", "age": 28, "belt": "brown", "stripes": 0})
bjj_student_record.append({"name": "indio", "age": 26, "belt": "purple", "stripes": 1})
bjj_student_record.append({"name": "nong", "age": 24, "belt": "blue", "stripes": 0})
bjj_student_record.append({"name": "boss", "age": 34, "belt": "white","stripes": 4})

print(bjj_student_record)
# %%
import json
import inputvalidator

with open("carpe_diem_bkk_copy.json", "r") as file:
    data = json.load(file)
  
# stripped down version of the display_student_records function from student_record_helper.py

for index, student in enumerate(data["student_roster"], start=1):
    print(f"{index}: {student['name']} - {student['age']} - {student['belt']} - {student['stripes']}")

# %%

# stripped down version of the add_new_student function from student_record_helper.py 

while True:
    name = inputvalidator.get_name("Enter new student's name: ")
    for student in data["student_roster"]:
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
data["student_roster"].append(new_student)
print(f"Student {name} added successfully.")

# %%

# reprint the student roster after adding a new student

for index, student in enumerate(data["student_roster"], start=1):
    print(f"{index}: {student['name']} - {student['age']} - {student['belt']} - {student['stripes']}")

# %%

# stripped down version of the find_student_by_name function from student_record_helper.py

while True:

    name = inputvalidator.get_name("Enter the student's name to search: ")

    for student in data["student_roster"]:
        if student["name"].lower() == name.lower():
            print(
                "STUDENT FOUND\n"
                f"Name: {student['name']}\n"
                f"Age: {student['age']}\n"
                f"Belt: {student['belt']}\n"
                f"Stripes: {student['stripes']}")
            break
            # return student
    else:
        break
        
    print("Student not found. Please try again.")

    
# %%
# data["student_roster"].append({"name": "win", "age": 24, "belt": "white", "stripes": 3})

# with open("carpe_diem_bkk_copy.json", "w") as file:
#     json.dump(data, file, indent=4)
# %%
