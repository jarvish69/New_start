import random

user_choice = input("Enter your choice (rock/paper/scissors): ").lower().strip()
computer_choice = random.choice(['rock', 'paper', 'scissors'])

print(f"Computer chose: {computer_choice}")

# Winning combinations
wins = [("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")]

if user_choice == computer_choice:
    print("It's a TIE! 🤝")
elif (user_choice, computer_choice) in wins:
    print("You WIN! 🎉")
else:
    print("You LOSE! 😭")