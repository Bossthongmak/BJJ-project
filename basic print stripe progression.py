# Next objective: 1. Add a new 'coral belt' and change current belt condition check for maximum level to maximum level implied from dictionary instead of 
                # just stating '5' because that is kinda of not intuitive innit. Makes it more scalable too
                # 2. Multiple students. Update value for promoted student and print value at the end.

# %% 
print('------------------------------')

belt_tier = {
        "white": 1,
        "blue": 2,
        "purple": 3,
        "brown": 4,
        "black": 5,
        "coral": 6
    }

belt_tier_inverted = {
        value: key for key, value in belt_tier.items()
    }
# %%
def get_belt_level(prompt: str) -> int:
    while True:
        user_input = input(prompt).strip().lower()
        if user_input in belt_tier:
            return belt_tier[user_input]
        else: 
            print("Invalid input. Please enter your belt level.")

def get_stripe_level(prompt: str) -> int:
    while True:

        try:
            user_input = int(input(prompt))

        except ValueError:

            print("Please enter a valid number.")
            continue
        
        if 0 <= user_input <= 4:
            return user_input
        else: 
            print("Invalid input. Please enter your stripe level (0-4).")
        
def get_bool_input_for_promotion(prompt: str) -> bool:
    
    truthy = {"yes", "y", "true", "t", "1"}
    falsy = {"no", "n", "false", "f", "0"}
    
    while True:
        user_input = input(prompt).strip().lower()
        if user_input in truthy:
            return True
        if user_input in falsy:
            return False
        print("Invalid input. Please enter 'yes' or 'no'.")

current_belt = get_belt_level("Enter belt: ")
current_stripe = get_stripe_level("Enter stripe: ")
ready_for_promotion = get_bool_input_for_promotion("Ready for promotion?: ")

# %%
if ready_for_promotion:    
    
    if current_belt == max(belt_tier.values()):
            print("Already at the highest belt!")
    else:
        if current_stripe < 4:
            current_stripe += 1
            print(f"congratulations on {current_stripe} stripes {belt_tier_inverted[current_belt]} belt!")

        else:
            current_belt += 1
            print(f"congratulations on your new {belt_tier_inverted[current_belt]} belt!") 
            current_stripe = 0
else:
    print("good luck next time!")
# %%

