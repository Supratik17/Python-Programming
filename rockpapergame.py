#Rock Paper game

import random

choices = ["rock", "paper", "scissors"]

while True:
    player = input("Enter rock, paper, or scissors or exit: ").lower()

    if player == "exit":
        print("Exiting the game... Goodbye!")
        break

    if player not in choices:
        print("Invalid choice! Please enter rock, paper, or scissors.")
        continue
    computer = random.choice(choices)
    if player == exit:
        print("exiting..")
        break;
    elif player == computer:
        print("computer: ",computer)
        print("It's a tie!")
    elif player == "rock":
        if computer == "paper":
            print("computer: ", computer)
            print("You Lose!")
        elif computer == "scissors":
            print("computer: ", computer)
            print("You win!")
    elif player == "paper":
        if computer == "rock":
            print("computer: ", computer)
            print("You win!")
        elif computer == "scissors":
            print("computer: ", computer)
            print("You lose!")
    elif player == "scissors":
        if computer == "rock":
            print("You lose!")
        elif computer == "paper":
            print("You win!")
    else:
        print("You Lose!")
print("Thanks for playing")