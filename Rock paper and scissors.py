import os
import time
import random

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class RockPaperScissors:
    def __init__(self):
        self.user_score = 0
        self.pc_score = 0
        self.choices_dict = {
            'rock': '''
---' ____)
      (_____)
      (_____)
      (____)
---.__(___)''',
            'paper': '''
    _______
---'  _____)
          _________)
          __________)
          _________)
---.________)''',
            'scissors': '''
 _________
---' ____)
          _________)
         __________)
        (____)
---.(___)'''
        }

    def show_rules(self):
        clear_screen()
        print('''
         ******* RULES ******
         1) You choose and the PC chooses.
         2) Rock smashes scissors -> Rock wins.
         3) Scissors cut paper -> Scissors win.
         4) Paper covers the rock -> Paper wins.
        ''')
        input("Press Enter to start the game...")

    def play_round(self):
        clear_screen()
        print(f"--- SCORE BOARD | You: {self.user_score}  VS  PC: {self.pc_score} ---")
        
        user_choice = input('\nPlease choose rock, paper, or scissors (or type "quit" to exit): ').strip().lower()

        if user_choice in ['quit', 'q']:
            return False

        if user_choice not in self.choices_dict:
            print('\n[!] Invalid choice. Please choose from the options!')
            time.sleep(2)
            return True

        pc_choice = random.choice(list(self.choices_dict.keys()))

        clear_screen()
        print(f"Your choice:\n{self.choices_dict[user_choice]}")
        print(f"\nPC choice:\n{self.choices_dict[pc_choice]}")
        print("=" * 40)

        if user_choice == pc_choice:
            print('\nIt\'s a tie! You both matched.')
        elif (user_choice == 'rock' and pc_choice == 'scissors') or \
             (user_choice == 'paper' and pc_choice == 'rock') or \
             (user_choice == 'scissors' and pc_choice == 'paper'):
            print(f'\nCongratulations! You won this round, {user_choice} beats {pc_choice}! 🎉')
            self.user_score += 1
        else:
            print(f'\nOh no! You lost this round, {pc_choice} beats {user_choice}. 💔')
            self.pc_score += 1

        print("=" * 40)
        input('\nPress Enter to continue to the next round...')
        return True

    def start(self):
        clear_screen()
        print('Welcome to:\n| Rock, Paper, Scissors Game |\n')
        rules_input = input('Press Enter to continue or type "help" to show the rules: ').strip().lower()
        
        if rules_input == 'help':
            self.show_rules()

        playing = True
        while playing:
            playing = self.play_round()

        clear_screen()
        print("=======================================")
        print("              GAME OVER                ")
        print("=======================================")
        print(f"Final Score -> You: {self.user_score} | PC: {self.pc_score}")
        if self.user_score > self.pc_score:
            print("\nVictory! You beat the computer! 🏆")
        elif self.user_score < self.pc_score:
            print("\nDefeat! The computer wins this time.")
        else:
            print("\nIt's a draw game!")
        print("=======================================")

if __name__ == "__main__":
    game = RockPaperScissors()
    game.start()
