# %%

import student_record_manager
import json

file_path = "carpe_diem_bkk.json"
seperator = "------------------------------"

menu_list = [
    {"1":"Display all student records",
    "2":"Find a student by name",
    "3":"Add a new student",
    "4":"Update an existing student's information",
    "5":"Promote a student to the next grade level",
    "6":"Exit the program"}
]
    
def open_json_file(file_path):
    with open(file_path, "r") as file:
        return json.load(file)

def save_json_file(file_path, data):
    with open(file_path, "w") as file:
        json.dump(data, file, indent=4)

# %%
bjj_school_record = open_json_file(file_path)

def main():

    print("Welcome to the BJJ School Student Record Manager!")
    print(seperator)
    
    while True:
        
        for menu in menu_list:
            for key, value in menu.items():
                print(f"{key}. {value}")
        print(seperator)
        
        choice = input("Please select an option (1-6): ")
        
        if choice == "1":
            student_record_manager.display_student_records(bjj_school_record["student_roster"])
        elif choice == "2":
            student_record_manager.find_student_by_name(bjj_school_record["student_roster"])
        elif choice == "3":
            student_record_manager.add_new_student(bjj_school_record["student_roster"])
            save_json_file(file_path, bjj_school_record)
        elif choice == "4":
            student_record_manager.update_student(bjj_school_record["student_roster"])
            save_json_file(file_path, bjj_school_record)
        elif choice == "5":
            student_record_manager.promote_student(bjj_school_record["student_roster"])
            save_json_file(file_path, bjj_school_record)
        elif choice == "6":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")
        
        print(seperator)

if __name__ == "__main__":
    main()

