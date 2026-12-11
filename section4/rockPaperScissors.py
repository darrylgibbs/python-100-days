import random

#Art for game

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___) \n
ROCK!
"""

paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________) \n
PAPER!
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___) \n
SCISSORS!
"""

welcome_art = """
####################################################################################


                    WELCOME TO THE ROCK, PAPER, SCISSORS GAME!!


####################################################################################
"""

print(welcome_art)

# Inputs
user_choice = int(input("What is your move? Type: \n"
                    "0 for Rock \n"
                    "1 for Paper \n"
                    "2 for Scissors \n \n"
                    "What do you choose: "))

computer_choice = random.randint(0, 2)

# Choices
game_choices = [rock, paper, scissors]

print(f"You chose {game_choices[user_choice]}")
print(f"The computer chose {game_choices[computer_choice]}")

loser = "You lose!"
winner = "You win!"
tie = "It's a tie!"

# Game Logic
if user_choice == 0 and computer_choice == 1:
    print(loser)
elif user_choice == 0 and computer_choice == 2:
    print(winner)
elif user_choice == 1 and computer_choice == 0:
    print(winner)
elif user_choice == 1 and computer_choice == 2:
    print(loser)
elif user_choice == 2 and computer_choice == 0:
    print(loser)
elif user_choice == 2 and computer_choice == 1:
    print(winner)
else:
    print(tie)