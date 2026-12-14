import random
import string


def random_password_generator():
    while True:
        try:
            password_length = int(
                input("Enter password length (minimum of 8 characters)\n")
            )
            if password_length < 8:
                raise ValueError(
                    "Password length must contain a minium of 8 characters\n"
                )

            options = {
                "1": ("Uppercase Letters", string.ascii_uppercase),
                "2": ("Lowercase Letters", string.ascii_lowercase),
                "3": ("Numbers", string.digits),
                "4": ("Symbols", string.punctuation),
            }

            print("\nCharacter types")
            for key, (name, chars) in options.items():
                print(f"{key}. {name}")

            selected_types = []
            while True:

                choice = input("\nSelect a character type (minimum of 2 types)\n")
                picked_numbers = []
                
                for number in choice.split(","):
                    number = number.strip()
                    
                    if number not in options:
                        raise ValueError("Invalid selection. Choose between 1 and 4.\n")
                    
                    if number in options and number not in picked_numbers:
                        picked_numbers.append(number)

                if len(picked_numbers) < 2:
                    print("You must select at least 2 type! Please try again. \n")
                    continue
                else:
                    selected_types = picked_numbers
                    break
                
            password = generate_password(options, selected_types, password_length)
            print(f"\nGenerated password: {password}\n")
                        
            while True:
                second_trial = input("would you like to generate another password\n 1. Yes \n 2. No \n")
                if second_trial == "1":
                    break
                elif second_trial == "2":
                    print("Thank you for using my Random Password Generator!")
                    return
                else:
                    print("Invalid selection. Please choose 1 or 2.")
                    continue
            break               
        except ValueError as e:
            print(e)


def generate_password(options: dict, selected_types: list, password_length: int):
    pool = ""
    chosen_types = []
    for number in selected_types:
        name, chars = options[number]
        pool += chars
        chosen_types.append(chars)

    password_list = []
    for chars in chosen_types:
        password_list.append(random.choice(chars))

    for _ in range(password_length - len(password_list)):
        password_list.append(random.choice(pool))

    random.shuffle(password_list)
    password = "".join(password_list)

    return password


random_password_generator()
