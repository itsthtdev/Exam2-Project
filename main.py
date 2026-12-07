"""
Program Name: Grand Opening at Chaos Coffee
Description: A funny choose-your-own-adventure story game where the user plays
             as a new barista trying to survive their first shift at a chaotic
             coffee shop using A, B, C, and D choices.
Author: Brent Sutton
Date Created: December 6, 2026
"""


def show_instructions():
    """Print the game title and basic instructions for the player."""
    print("==========================================")
    print("   WELCOME TO GRAND OPENING: CHAOS COFFEE ")
    print("==========================================")
    print("Instructions: Read each scene and type A, B, C, or D.")
    print("Your choices will decide if you survive your first shift!")
    print()


def get_choice(option_a, option_b, option_c, option_d):
    """Show the four choices and keep asking until the user enters A, B, C, or D."""
    print(option_a)
    print(option_b)
    print(option_c)
    print(option_d)

    # Loop until the user types a valid letter
    while True:
        choice = input("\nEnter your choice (A, B, C, or D): ")
        choice = choice.strip().upper()

        if choice == "A" or choice == "B" or choice == "C" or choice == "D":
            return choice
        else:
            print("Invalid input! Please enter A, B, C, or D.")


def morning_rush():
    """Scene 1: Handle the first customer and return the boss's mood."""
    print("\n--- SCENE 1: THE MORNING RUSH ---")
    print("Your manager hands you an apron and sprints out the door to 'buy milk.'")
    print("A line of 12 angry commuters stares at you. The first guy orders a 'Quad-Shot")
    print("Oat-Milk Extra-Hot Inverted Macchiato.' You have no idea what that is.\n")

    choice = get_choice(
        "A) Confidently steam regular milk and hope he doesn't notice.",
        "B) Panic, unplug the espresso machine, and pretend the power went out.",
        "C) Google the recipe under the counter while stalling with small talk.",
        "D) Hand him hot tap water with a cinnamon stick and call it 'deconstructed.'",
    )

    if choice == "A":
        print("\nHe takes a sip, nods slowly, and says, 'Best coffee in town.' Crisis averted!")
        return "happy"
    elif choice == "B":
        print("\nThe lights are still on. Everyone stares in silence. Your boss sees this on camera.")
        return "angry"
    elif choice == "C":
        print("\nYou nail the recipe! He leaves a $5 tip, and the line starts moving.")
        return "happy"
    else:
        print("\nHe stares at the cinnamon stick in horror and leaves a 1-star review.")
        return "angry"


def espresso_disaster():
    """Scene 2: Handle the broken espresso machine and return True if fixed."""
    print("\n--- SCENE 2: THE ESPRESSO EXPLOSION ---")
    print("At noon, the espresso machine starts shaking like a rocket and shooting steam.")
    print("What do you do?\n")

    choice = get_choice(
        "A) Hit it gently with a rubber mallet like an old TV.",
        "B) Throw a stack of napkins over it and walk away slowly.",
        "C) Read the 'Emergency Shutoff' sticker on the side of the machine.",
        "D) Live-stream it on TikTok for clout.",
    )

    if choice == "A":
        print("\nSomehow, that actually works! The machine purrs back to normal.")
        return True
    elif choice == "B":
        print("\nThe napkins launch into the ceiling fan like confetti. Not good.")
        return False
    elif choice == "C":
        print("\nYou flip the red switch and safely stop the steam. Smart move!")
        return True
    else:
        print("\nYou get 10,000 views, but the machine sprays foam all over the pastry case.")
        return False


def final_inspection(boss_mood, machine_fixed):
    """Scene 3: Check what happened in Scenes 1 and 2 and print the ending."""
    print("\n--- SCENE 3: CLOSING TIME ---")
    print("Your manager finally walks back in holding one carton of milk and looks around.")

    if boss_mood == "happy" and machine_fixed == True:
        print("The customers are happy and the shop is clean. You get promoted! YOU WIN!")
    elif boss_mood == "angry" and machine_fixed == False:
        print("Foam is dripping from the ceiling and Yelp is blowing up. You're fired! GAME OVER!")
    else:
        print("Your manager sighs, hands you a mop, and says, 'See you tomorrow.' YOU SURVIVED!")


def main():
    """Main function to run the game and ask if the player wants to play again."""
    show_instructions()

    play_again = "Y"
    while play_again == "Y":
        boss_mood = morning_rush()
        machine_fixed = espresso_disaster()
        final_inspection(boss_mood, machine_fixed)

        play_again = input("\nDo you want to play another shift? (Y/N): ")
        play_again = play_again.strip().upper()

    print("\nClocking out! Thanks for playing.")


main()