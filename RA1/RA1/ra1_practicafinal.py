"""
STEAMARCADE LAUNCHER - SIMULADOR DE PORTAL DE JUEGOS RETRO
Propósito: Simular un portal de lanzamientos de juegos retro con opciones de suscripción y
consumo de red.
Autor: Paula Canela Pérez
"""

# constantes
MAX_ATTEMPTS = 3
IN_BALANCE = 100.00  # Saldo inicial del usuario
PULL_COST = 30.00  # Costo por cada tirada
RECHARGE_CREDITS = 50.00  # Recarga de créditos
SPECIAL_CHARACTERS = "!@#$%*?"

# variables
registered_user = ""
registered_password = ""
is_authenticated = False
actual_balance = IN_BALANCE

# Bucle while principal, el menú
while True:
    print("\n(˶ᵔ ᵕ ᵔ˶) ‹𝟹 𝑺𝑻𝑬𝑨𝑴𝑨𝑹𝑪𝑨𝑫𝑬 𝑳𝑨𝑼𝑵𝑪𝑯𝑬𝑹 ⋅°❀⋆.ೃ࿔*:･")
    print("1. Register User")
    print("2. Login")
    print("3. Get into the Arcade (Login Required)")
    print("4. Go out")

    choice = input("Select an option (1-4): ").strip()

    # Valida opcion correcta
    while choice not in ["1", "2", "3", "4"]:
        print("Invalid option. Please select a number between 1 and 4.")
        choice = input("Select an option (1-4): ").strip()

    # match case para las opciones del menu
    match choice:
        case "1":
            print("\n⋆‧⋆˚࿔⭑.ᐟ User Registration ⋆˚࿔⭑.ᐟ")
            valid_email = False

            # Validar email
            while not valid_email:
                email = input("Enter you email (it must contain '@', end with '.com' or '.es' and without spaces): ")
                if "@" in email and (email.endswith(".com") or email.endswith(".es")) and " " not in email:
                    valid_email = True
                    registered_user = email
                else:
                    print("Invalid email format. Please try again.")

            # Validar contraseña
            valid_password = False
            while not valid_password:
                password = input(
                    f"Introduce a password (min 8 characters, 1 mayus, 1 number, 1 of {SPECIAL_CHARACTERS}): ")

                has_length = len(password) >= 8
                has_upper = False
                has_number = False
                has_special = False

                # bucle for para comprobar los requisitos de la contraseña
                for character in password:
                    if character.isupper():
                        has_upper = True
                    elif character.isdigit():
                        has_number = True
                    elif character in SPECIAL_CHARACTERS:
                        has_special = True

                if has_length and has_upper and has_number and has_special:
                    valid_password = True
                    registered_password = password
                else:
                    print("Password does not meet the requirements. Please try again.")

            print("\nUser registered successfully!")

        # caso 2, para login de usuario, con control de intentos
        case "2":
            print("\n⋆˚࿔⭑.ᐟ User Login ⋆˚࿔⭑.ᐟ")

            # comprueba si se ha loggeado el user
            if registered_user == "":
                print("No user registered. Please register first.")
            elif is_authenticated:
                print("User already logged in.")
            else:
                failed_attempts = 0

                # bucle while para controlar los intentos de login
                while failed_attempts < MAX_ATTEMPTS and not is_authenticated:
                    email_input = input("Enter your registered email: ")
                    password_input = input("Enter your registered password: ")

                    # compara los datos introducidos con los registrados
                    if email_input == registered_user and password_input == registered_password:
                        is_authenticated = True
                        print("Login successful!")
                    else:
                        failed_attempts += 1
                        print(f"Incorrect credentials. Attempt {failed_attempts} of {MAX_ATTEMPTS}.")

                    if failed_attempts == MAX_ATTEMPTS:
                        print("Maximum login attempts reached. Please try again later.")

        # caso 3, para entrar en el arcade, con control de login y saldo
        case "3":
            print("\n⋆˚࿔⭑.ᐟ The Arcade ⋆˚࿔⭑.ᐟ")

            if not is_authenticated:
                print("Access denied. Please log in first.")
            else:
                in_arcade = True

                while in_arcade:
                    print(f"\n ₍^. .^₎⟆ ┊ ARCADE SALON (Credits: {actual_balance})")
                    print(f"1. Pull gacha (Cost: {PULL_COST} credits)")
                    print(f"2. Recharge credits (Recharge: {RECHARGE_CREDITS} credits)")
                    print("3. Exit Arcade and return to main menu")

                    arcade_choice = input("Select an option (1-3): ").strip()

                    while arcade_choice not in ["1", "2", "3"]:
                        print("Invalid option. Please select a number between 1 and 3.")
                        arcade_choice = input("Select an option (1-3): ").strip()

                    match arcade_choice:
                        case "1":
                            if actual_balance < PULL_COST:
                                print("Insufficient credits for a pull. Please recharge.")
                            else:
                                actual_balance -= PULL_COST
                                print("Pull successful! Enjoy your game!")

                                # PREMIO GACHA:
                                lucky_number = int(input("Enter a lucky number to pull: "))
                                if lucky_number % 2 == 0:
                                    print("⭐💎 Congratulations! You got a LEGENDARY SKIN!")
                                else:
                                    print("🧪 You got a common reward (Health Potion).")

                        case "2":
                            actual_balance += RECHARGE_CREDITS
                            print(f"Credits recharged! New balance: {actual_balance} credits.")

                        case "3":
                            in_arcade = False
                            print("\nExiting the arcade. Returning to main menu.")

        case "4":
            print("Exiting the launcher. Goodbye!")
            break
