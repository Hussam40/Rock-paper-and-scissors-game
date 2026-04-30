import random

asci_rock = '''
---' ____)
     (_____)
     (_____)
     (____)
---.__(___)'''

asci_paper = '''
    _______
---'  _____)
      _________)
      __________)
      _________)
---.________)'''

asci_scissors = '''
 _________
---' ____)
     _________)
    __________)
    (____)
---.(___)'''

print('Welcome to:\n| paper, rock, scissors play |\n')

rules = input('Press enter to continue or write (Help) to show the rules...').strip().lower()
if rules == 'help':
   print('''
         ******* RULES ******
         1) You choose and the PC chooses.
         2) Rock smashes scissors -> rock wins.
         3) Scissors cut paper -> scissors win.
         4) Paper covers the rock -> paper wins.''')

user_score = 0
pc_score = 0

while True:
    user_choice = input('\nPlease choose rock, paper, or scissors (or type "quit" to exit): ').strip().lower()

    if user_choice == 'quit':
        print(f'\nThanks for playing! Final Score:')
        print(f'You: {user_score} | PC: {pc_score}')
        break

    if user_choice not in ['rock', 'paper', 'scissors']:
        print('\nInvalid choice. Please choose from the options!')
        continue

    if user_choice == 'rock':
        print(f'\nYour choice:\n{asci_rock}')
    elif user_choice == 'paper':
        print(f'\nYour choice:\n{asci_paper}')
    else:
        print(f'\nYour choice:\n{asci_scissors}')

    choices = ['rock', 'paper', 'scissors']
    pc_choice = random.choice(choices)

    if pc_choice == 'rock':
        print(f'\nPc choice:\n{asci_rock}')
    elif pc_choice == 'paper':
        print(f'\nPc choice:\n{asci_paper}')
    else:
        print(f'\nPc choice:\n{asci_scissors}')

    if user_choice == pc_choice:
        print('\nYou matched!')
    elif (user_choice == 'rock' and pc_choice == 'scissors') or \
         (user_choice == 'paper' and pc_choice == 'rock') or \
         (user_choice == 'scissors' and pc_choice == 'paper'):
        print(f'\nCongratulations!, You won, Because {user_choice} beats {pc_choice}')
        user_score += 1
    else:
        print(f'\nOh no!, You lost, Because {pc_choice} beats {user_choice}')
        pc_score += 1

    print(f'\nScore -> You: {user_score} | PC: {pc_score}')