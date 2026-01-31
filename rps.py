import random

ai_choice = random.choice(["Rock", "Paper", "Scissors"])

users_choice = input("Pick one: R, P, S ")

while True:
    if users_choice == "R" and ai_choice == "Paper":
        print("You lose!")
    elif users_choice == "R" and ai_choice == "Scissors":
        print("You win!")
    elif users_choice == "R" and ai_choice == "Rock":
        print("Thats a tie!")
    break
