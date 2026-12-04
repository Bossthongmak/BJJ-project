# %%

import student_record_helper
import json

with open("carpe_diem_bkk_copy.json", "r") as file:
    carpe_diem_bkk = json.load(file)

student_record_helper.display_student_records(carpe_diem_bkk["student_roster"])
print('------------------------------')

student_record_helper.find_student_by_name(carpe_diem_bkk["student_roster"])
print('------------------------------')
# %%
student_record_helper.add_new_student(carpe_diem_bkk["student_roster"])
print('------------------------------')

student_record_helper.update_student(carpe_diem_bkk["student_roster"])
print('------------------------------')

# # %%
# student_record_helper.promote_student(carpe_diem_bkk["student_roster"])
# print('------------------------------')

# student_record_helper.display_student_records(carpe_diem_bkk["student_roster"])
# print('------------------------------')
# # %%
