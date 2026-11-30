import random 

number = random.randint(1, 100)
attempt = 0

print('---Guess a number---')
print('Try to guess a number from 1 to 100.\nTry to guess it!')

while True:
    try:
        user_answer = int(input('Enter a number from 1 to 100: '))
        if user_answer > number:
            print(f'The number is smaller than {user_answer}.\nTry again ')
            attempt += 1
        elif user_answer < number:
            print(f'The number is bigger than {user_answer}.\nTry again. ')
            attempt += 1
        elif user_answer == number:
            attempt += 1
            break
    except ValueError:
        print("Enter a number(1/100)")

print(f'Congratulations! You have guessed a number in {attempt} attempts.')
