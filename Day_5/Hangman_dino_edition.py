from random import choice
from os import system
#variables
word_list = ['tryranosoarous', 'brachiosorous', 'triceretops', 'indomonousrex']
correct_letters = []
incorrect_letters = []
tries = 6
right_answers = 0
game_over = False

#function to choose a word for game
def chosen_word(list_of_words):
    chosen_word = choice(list_of_words)
    different_letters = len(set(chosen_word))
    return chosen_word, different_letters

#function to ask user to enter one letter
def ask_a_letter():
    chosen_letter = ''
    is_valid = False
    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    while not is_valid:
        chosen_letter = input('Enter a letter: ')
        if chosen_letter in alphabet and len(chosen_letter) == 1:
            is_valid = True
        else:
            print("Your haven't entered a correct letter")
    return chosen_letter

#display the board for the user
def show_new_board(chosen_word):
    hidden_list = []
    for l in chosen_word:
        if l in correct_letters:
            hidden_list.append(l)
        else:
            hidden_list.append('_')
    print(' '.join(hidden_list))

#check the letter the user has entered to see if it is in the chosen word
def check_letter(chosen_letter, hidden_word,tries, matches):
    end= False
    if chosen_letter in hidden_word and chosen_letter not in correct_letters:
        correct_letters.append(chosen_letter)
        matches += 1
    elif chosen_letter in hidden_word and chosen_letter in correct_letters:
        print('You have already found that letter!')
    else:
        incorrect_letters.append(chosen_letter)
        tries -= 1

    if tries == 0:
        end = lose()
    elif matches == unique_letters:
        end = win(hidden_word)
    return tries, end, matches

#lose function
def lose():
    print("You don't have any lives left.")
    print("The hidden word was " + word)

    return True

#win function
def win(revealed_word):
    show_new_board(revealed_word)
    print("Congratulations! \nYou guessed the word, \nyou won!")

    return True

word, unique_letters = chosen_word(word_list)
while not game_over:
    print("\n", '*' * 20, '\n')
    show_new_board(word)
    print('\n')
    print('Incorrect letters: ' + '_'.join(incorrect_letters))
    print(f'Tries: {tries}')
    print('*' * 20)
    letter = ask_a_letter()
    tries, over, right_answers = check_letter(letter, word, tries, right_answers)
    game_over = over