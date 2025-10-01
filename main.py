import random

rock = "✊"
paper = "✋"
scissors = "✌️"

rpc = [rock, paper, scissors]

while True:
    user_choice = int(input("\nChoose 0 for Rock, 1 for Paper, 2 for Scissors: \n"))
    
    if user_choice < 0 or user_choice > 2:
        print("\nInvalid choice. You lose!\n")
    else:
        computer_choice = random.randint(0, 2)
        
        print(f"\nYou chose: {rpc[user_choice]}\n")
        print(f"\nComputer chose: {rpc[computer_choice]}\n")
        
        if user_choice == computer_choice:
            print("\nIt's a Draw!\n")
        elif (user_choice == 0 and computer_choice == 2) or \
             (user_choice == 1 and computer_choice == 0) or \
             (user_choice == 2 and computer_choice == 1):
            print("\nYou win! 🎉\n")
        else:
            print("\nYou lose! 🤖\n")
    
    play_again = input("\nPlay again? (y/n): ").lower()
    if play_again != "y":
        break
    else:
        print("good bye !")
