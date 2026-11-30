import random

print('let`s play rock, paper, scissors')
rps = ['rock', 'paper', 'scissors']

attempt = 0
win_attempt = 0 
lose_attempt = 0

while True:
    random_choice = random.choice(rps)
    guest_input = input('Input your choise rock, paper or scissors(1/2/3), you have 3 attemopts: ')
    if guest_input == '1':
        print(random_choice)
        if random_choice == 'rock':
            print('Draw.')
        elif random_choice == 'paper':
            print('You lose!')
            lose_attempt += 1
        else:
            print('You win!')
            win_attempt +=1
    if guest_input == '2':
        print(random_choice)
        if random_choice == 'paper': 
            print('Draw.')
        elif random_choice == 'scissors':
            print('You lose!')
            lose_attempt += 1
        else:
            print('You win!')
            win_attempt +=1
    if guest_input == '3':
        print(random_choice)
        if random_choice == 'scissors':
            print('Draw.')
        elif random_choice == 'rock':
            print('You lose!')
            lose_attempt += 1
        else:
            print('You win!')
            win_attempt +=1
    attempt += 1
    if attempt != 4:
        print(f'you have {4 - attempt} attempts left!')
    elif attempt == 4:
        break
        
if win_attempt > lose_attempt:
    print(f"Congratulations! You win! you have {win_attempt} wins") 
elif lose_attempt > win_attempt:
    print(f'Better luck next time! You lose! you have {lose_attempt} loses')