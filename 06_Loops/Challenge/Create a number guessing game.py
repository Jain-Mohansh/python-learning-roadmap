# Create a number guessing game
import random

def gameplay():
    number = random.randint(1,100)
    while True:
        guess = input('Enter your guess (1-100) : ').strip()
        if not guess.isdecimal() or not 1 <= int(guess) <= 100:
            print('Enter a number from 1 to 100.')
            continue
        guess = int(guess)
        if guess == number:
            print('You Win!!!')
            break
        elif guess > number:
            print('Your guess is greater than the number.')
        else:
            print('Your guess is smaller than the number.')

def replay():
    gameplay()
    while True:
        re_play = input('Do you want to play again? : ').capitalize()
        if re_play == 'Yes':
            gameplay()
        else:
            print('Thanks for playing.')
            break
replay()
