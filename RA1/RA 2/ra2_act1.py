"""
RA 2 ACTIVIDAD 1
RPG Retro-Console Menu (SteamArcade)

Menú de consola retro para un juego RPG,
con opciones de ataque, defensa y magia.

PAULA CANELA PÉREZ
"""


def show_intro_retro():
    """
    Muestra el encabezado del programa

    """
    print("=" * 40)
    print("      STEAMARCADE RPG SYSTEM  v1.0        ")
    print("       [MUEBLE RETRO - OPERATIVO]        ")
    print("=" * 40)


def show_main_menu():
    """
    Muestra el menú principal del juego

    """
    print("\n *** MENÚ DE CONTROL *** ")
    print("[1] Start RPG cartridge: Chrono Trigger")
    print("[2] Check credit slot status")
    print("[3] View development credits")
    print("[4] Console shutdown")


def show_development_credits():
    """
    Muestra los créditos de desarrollo del juego

    """
    print("\nDevelopment credits:")
    print("--------------------------------------------------")
    print("            STEAMARCADE OS - DESARROLLO")
    print("            Lead Developer: Equipo de Sistemas")
    print("            Copyright (c) 2026 Retro Gaming Corp.")
    print("            All rights reserved.")
    print("--------------------------------------------------")


while True:
    show_main_menu()
    arcade_choice = input("Select an option (1-4): ").strip()

    while arcade_choice not in ["1", "2", "3", "4"]:
        print("Invalid option. Please select a number between 1 and 4.")
        arcade_choice = input("Select an option (1-4): ").strip()

    match arcade_choice:
        case "1":
            print("\nLoading ROM... ¡Chrono Trigger is ready to play!")

        case "2":
            print("\nChecking credit slot status...")
            print("\nCredits slot: [05] detected credits.")

        case "3":
            show_development_credits()

        case "4":
            print("\nShutting down the console. Goodbye!")
            break
        case _:
            print("Invalid option. Please select a number between 1 and 4.")
            continue
