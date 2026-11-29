from validations.inputs import is_valid_input


def hit_or_stand()-> bool:
    valid_input = False
    while not valid_input:
        user_choice = input("Draw or stand? [d/s]:").strip().lower()
        if is_valid_input(user_choice):
            valid_input = True
        else:
            print("Invalid choice")
    return user_choice