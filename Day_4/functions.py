from random import *

def want_to_play(user):
    begin = ''
    noes = 0
    while begin != True:
        guess_ready = input('Would you like to guess the number? (yes/no)')
        match guess_ready.lower():
            case 'yes':
                print('Great, lets begin')
                begin = True
            case 'no':
                noes += 1
                if noes < 3:
                    print('Ok, let me know when you are ready')
                    begin = False
                elif 3 < noes < 5:
                    print(f'Oh comon {user}, I really want to play with you! ')
                else:
                    print(f'{user}, you\'re being mean and that is unappropriate! ')
            case _:
                print('Sorry, I didn\'t get that. Please answer yes or no.')
                begin = False
                noes += 1


def play_again():
    play = input('Would you like to play again? (yes/no)')
    if play == 'yes':
        print("Awesome, Lets play again!")
        game()
    else:
        print('Ok, have a great day and enjoy the weather!')
        print('Thank you for playing!')


def game():
    guess_total = 0
    computer_number = randint(1, 101)

    while guess_total <= 8:
        guess_answer = input('What is your guess?')
        if guess_answer.isalpha():
            print('Sorry, I didn\'t get that. You did not enter a number. Guess again.')
            guess_total += 1
            continue
        else:
            match int(guess_answer):
                case guess_answer if guess_answer == computer_number:
                    print(f'You guessed my number {computer_number} in {guess_total} guesses!')
                    play_again()
                    break
                case guess_answer if guess_answer > computer_number:
                    print("Sorry, your guess is too high.")
                    guess_total += 1
                case guess_answer if guess_answer < computer_number:
                    print("Sorry, your guess is too low.")
                    guess_total += 1
                case _:
                    print('Sorry, I didn\'t get that. Please enter a number.')
        if guess_total >= 8:
            print(f'Game Over, My number was {computer_number}. Better luck next time.')
            play_again()
            break

            str.