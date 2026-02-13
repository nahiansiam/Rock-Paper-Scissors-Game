import random

print("=== Rock Paper Scissors ===")

options = ["rock", "paper", "scissors"]

while True:
    player_choice = input("\nChoose rock, paper, or scissors (type 'exit' to stop): ").strip().lower()

    if player_choice == "exit":
        print("Game closed. See you again!")
        break

    if player_choice not in options:
        print("Wrong input! Please choose correctly.")
        continue

    cpu_choice = random.choice(options)

    print(f"Computer selected: {cpu_choice}")

    # Result checking
    if player_choice == cpu_choice:
        print("Result: Draw 🤝")

    elif (
        (player_choice == "rock" and cpu_choice == "scissors") or
        (player_choice == "paper" and cpu_choice == "rock") or
        (player_choice == "scissors" and cpu_choice == "paper")
    ):
        print("Result: You Win 🎉")

    else:
        print("Result: Computer Wins 🤖")
