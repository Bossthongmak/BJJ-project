import belt_data

def get_name(prompt: str) -> str:
    while True:
        user_input = input(prompt).strip()
        if user_input:
            return user_input
        else:
            print("Invalid input. Please enter a valid name.")

def get_age(prompt: str) -> int:
    while True:
        try:
            user_input = int(input(prompt).strip())
            if user_input > 0:
                return user_input
            else:
                print("Invalid input. Please enter a positive integer for age.")
        except ValueError:
            print("Invalid input. Please enter a valid integer for age.")

def get_belt_level(prompt: str) -> str:
    while True:
        user_input = input(prompt).strip().lower()
        if user_input in belt_data.belt_tier:
            return user_input
        else: 
            print("Invalid input. Please enter your belt level.")

def get_stripe_level(prompt: str) -> int:
    while True:

        try:
            user_input = int(input(prompt).strip())

        except ValueError:

            print("Please enter a valid number.")
            continue
        
        if 0 <= user_input <= belt_data.MAX_STRIPE:
            return user_input
        else: 
            print(f"Invalid input. Please enter your stripe level (0-{belt_data.MAX_STRIPE}).")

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
