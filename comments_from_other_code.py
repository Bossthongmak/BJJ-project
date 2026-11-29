
# current_belt = inputvalidator.get_belt_level("Enter belt: ")
# current_stripe = inputvalidator.get_stripe_level("Enter stripe: ")
# ready_for_promotion = inputvalidator.get_bool_input_for_promotion("ready for promotion?: ")

# -------------------------------------------------------------------------------------------------------------------------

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