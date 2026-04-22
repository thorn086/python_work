from functions import want_to_play, game

# get user information
user_name = input('Hello honored guest, what is your name?')
print(f'Hello, {user_name}! Lets play a game. I have chosen a random number between 1 and 100. You will have 8 attempts to see if you can guess my number. Are you ready for the challenge?')

# game start
want_to_play(user_name)
game()


