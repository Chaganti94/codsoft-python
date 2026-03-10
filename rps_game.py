import random 
user_score = 0
computer_score = 0
choices = ["rock","paper","scissors"]
print("====ROCK PAPER SCISSORS GAME====")
while True:
    user_choice = input("\nEnter rock,paper,or scissors:").lower()
    if user_choice not in choices:
        print("Inavalid choice! Try again.")
        continue
    computer_choice = random.choice(choices)
    print("You choice:",user_choice)
    print("Computer choice:",computer_choice)
    if user_choice == computer_choice:
        print("It's a tie!")
    elif ((user_choice == "rock" and computer_choice == "scissors") or (user_choice == "paper" and computer_choice == "rock") or (user_choice == "scissors" and computer_choice == "paper")):
        print("You win!")
        user_score += 1
    else:
        print("Computer wins!")
        computer_score += 1
    print("\nScore:")
    print("You:",user_score)
    print("Computer::",computer_score)
    play_again = input("\nDo you want to play again?(yes/no):").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break