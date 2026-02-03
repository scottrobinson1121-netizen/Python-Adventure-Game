print("Setup working correctly!")
import time

def print_pause(message):
    """Helper function to print text with a delay for better UX."""
    print(message)
    time.sleep(1.5)

def forest_path(name):
    """Task 3: Describes the forest scenario and handles choices."""
    print_pause(f"\n{name}, you walk into a dense forest filled with ancient trees.")
    choice = input("Do you want to (1) follow the river or (2) climb a tree? ")

    if choice == '1':
        print_pause("\nYou follow the river and find a hidden waterfall.")
        print_pause("Behind the water is a secret chamber...")
        return "win"
    elif choice == '2':
        print_pause("\nYou climb a tall tree but a branch snaps!")
        print_pause("You fall and hurt your leg, forcing you to turn back.")
        return "lose"
    else:
        print_pause("\nInvalid choice. You wander in circles until you are exhausted.")
        return "lose"

def cave_path(name):
    """Task 4: Describes the cave scenario and handles choices."""
    print_pause(f"\n{name}, you enter a damp cave. It is pitch black.")
    choice = input("Do you want to (1) light a torch or (2) proceed in the dark? ")

    if choice == '1':
        print_pause("\nThe torch reveals a safe path and a golden chest at the end!")
        return "win"
    elif choice == '2':
        print_pause("\nYou trip over a jagged rock in the dark and fall into a deep pit.")
        return "lose"
    else:
        print_pause("\nInvalid choice. The silence of the cave is overwhelming.")
        return "lose"

def start_game():
    """Task 2: Introduction and initial path selection."""
    print("\n" + "="*30)
    print("QUEST FOR THE LEGENDARY TREASURE")
    print("="*30)
    
    name = input("Enter your explorer name: ")
    print_pause(f"\nGreetings, {name}. Your quest is to find the hidden treasure.")
    
    # Task 5: Loop until completion
    while True:
        choice = input("\nWhere will you go? (1) Dark Forest or (2) Mysterious Cave? ")
        
        if choice == '1':
            result = forest_path(name)
            break
        elif choice == '2':
            result = cave_path(name)
            break
        else:
            print("Please enter 1 or 2.")

    # Determine outcome
    if result == "win":
        print_pause("\nCONGRATULATIONS! You found the treasure and completed the quest!")
    else:
        print_pause("\nADVENTURE FAILED. You did not find the treasure.")

def main():
    """Main loop to handle game restarts."""
    while True:
        start_game()
        restart = input("\nWould you like to play again? (yes/no): ").lower()
        if restart != "yes":
            print("Thanks for playing, explorer. Goodbye!")
            break

if __name__ == "__main__":
    main()