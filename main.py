# Next objective:
                # 1. Multiple students; Update value for promoted student and print value at the end.
                # 2. Multiple Promotion; More than one stripes.

# %% 
print('------------------------------')

import belt_data
import inputvalidator
import student_record
# %%
MAX_STRIPE = 4

student_record.display_student_records(student_record.bjj_student_record)

# %%

# current_belt = inputvalidator.get_belt_level("Enter belt: ")
# current_stripe = inputvalidator.get_stripe_level("Enter stripe: ")
# ready_for_promotion = inputvalidator.get_bool_input_for_promotion("ready for promotion?: ")

student_record.add_new_student(student_record.bjj_student_record)

print('------------------------------')

student_record.display_student_records(student_record.bjj_student_record)

searched_student = student_record.find_student_by_name(student_record.bjj_student_record)

print(f"Found student: {searched_student}")

# if ready_for_promotion:    
    
#     if current_belt == max(belt_data.belt_tier.values()):
#             print("Already at the highest belt!")
#     else:
#         if current_stripe < MAX_STRIPE:
#             current_stripe += 1
#             print(f"congratulations on {current_stripe} stripes {belt_data.belt_tier_inverted[current_belt]} belt!")

#         else:
#             current_belt += 1
#             print(f"congratulations on your new {belt_data.belt_tier_inverted[current_belt]} belt!") 
#             current_stripe = 0
# else:
#     print("good luck next time!")
# %%

