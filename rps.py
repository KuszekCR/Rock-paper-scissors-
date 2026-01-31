import random


# The rules of the game will be set up from a dictionary, so it becomes cleaner and easier to understand.
rules = {"R": {"Rock": "tie", "Paper": "lose", "Scissors": "win"},
"S": {"Rock": "lose", "Paper":"win", "Scissors": "tie"},
"P": {"Rock": "win", "Paper":"tie", "Scissors": "lose"}
}

# This will allow the AI to choose from one of the elements inside the list:
ai_choice = random.choice(["Rock", "Paper", "Scissors"])

choices = {"R": "Rock", "P": "Paper", "S": "Scissors"}

while True:

    user_choice = input("Pick one: R, P, S or Q(to quit the game) ").upper() # Upper so the word will always be upper cased.

# Here we are going to add an option so the player can quit the game.
    if user_choice == "Q":
        break

    elif user_choice not in ("R", "P", "S"):
        print("Invalid choice")
        continue
    
    print(f"You chose: {choices[user_choice]}")
    print(f"AI chose: {ai_choice}")

# Here comes the line that really defines the game´s logic.
    result = rules[user_choice][ai_choice]
# This line makes two consecutive acceses to dictionaries. 

    if result == "win":
        print("You win!")
    elif result == "lose":
        print("You lose!")
    else:
        print("It's a tie!")