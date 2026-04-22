"""
Creating a game like space invaders to work with pygame imports
"""


import pygame
import random
import math
from pygame import mixer
#Initialize pygame
pygame.init()
#VARIABLES

#Create the screen
SCREEN = pygame.display.set_mode((800,600))
BACKGROUND = pygame.image.load('assets/outerspace.jpg')
#TITLE AND ICON and SCORE variables
pygame.display.set_caption('Space Invaders')
ICON = pygame.image.load('assets/spaceship.png')
pygame.display.set_icon(ICON)
SCORE = 0
HIGH_SCORE = 0
my_font = pygame.font.SysFont('comicsansms', 32)
text_x = 10
text_y = 50
high_score_x = 10
high_score_y = 10

#SOUND EFFECTS
mixer.init()
mixer.music.load('assets/background_music.mp3')
mixer.music.set_volume(0.6)
mixer.music.play(-1)

#GAME OVER FUNCTION
def final_game_text():
    game_over_text = my_font.render('GAME OVER', True, (255,255,255))
    SCREEN.blit(game_over_text, (305,250))

def end_game_prompt() -> bool:
    """
    Returns True to play again, False to exit.
    Re-draws GAME OVER + score + high score while waiting for Y/N.
    """
    prompt_text = my_font.render("Play again? (Y = yes, N = no)", True, (255, 255, 255))
    clock = pygame.time.Clock()

    while True:
        SCREEN.blit(BACKGROUND, (0, 0))
        final_game_text()

        # Keep showing the final score + current high score on the game over screen
        show_score(text_x, text_y)
        show_high_score(high_score_x, high_score_y, HIGH_SCORE)

        SCREEN.blit(prompt_text, (190, 300))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_y:
                    return True
                if event.key in (pygame.K_n, pygame.K_ESCAPE):
                    return False

        clock.tick(60)

def reset_game_state():
    global SCORE, PLAYER_X, PLAYER_Y, PLAYER_X_CHANGE, PLAYER_Y_CHANGE
    global BULLET_X, BULLET_Y, VISIBLE_BULLET
    global ALIEN_X, ALIEN_Y, ALIEN_X_CHANGE

    SCORE = 0

    PLAYER_X = 368
    PLAYER_Y = 500
    PLAYER_X_CHANGE = 0
    PLAYER_Y_CHANGE = 0

    BULLET_X = 0
    BULLET_Y = 500
    VISIBLE_BULLET = False

    for enemy in range(NUMBER_OF_ALIENS):
        x, y = random_alien()
        ALIEN_X[enemy] = x
        ALIEN_Y[enemy] = y
        ALIEN_X_CHANGE[enemy] = 0.4

#CREATE RANDOM ALIEN POSITION FUNCTION
def random_alien():
    alien_x = random.randint(0, 736)
    alien_y = random.randint(50, 200)
    return alien_x, alien_y

#ADD PLAYER VARIABLES
PLAYER = pygame.image.load('assets/space-ship.png')
PLAYER_X = 368
PLAYER_Y = 500
PLAYER_X_CHANGE = 0
PLAYER_Y_CHANGE = 0

#ADD ALIEN VARIABLES
ALIEN = []
ALIEN_X, ALIEN_Y = [],[]
ALIEN_X_CHANGE = []
ALIEN_Y_CHANGE = []
NUMBER_OF_ALIENS = 8
for e in range(NUMBER_OF_ALIENS):
    ALIEN.append(pygame.image.load('assets/alien-ship.png'))
    ALIEN_X1, ALIEN_Y2 = random_alien()
    ALIEN_X.append(ALIEN_X1)
    ALIEN_Y.append(ALIEN_Y2)
    ALIEN_X_CHANGE.append(0.4)
    ALIEN_Y_CHANGE.append(35)

#ADD BULLET VARIABLES
BULLET = pygame.image.load('assets/missile.png')
BULLET_X = 0
BULLET_Y = 500
BULLET_X_CHANGE = 0
BULLET_Y_CHANGE = 2.5
VISIBLE_BULLET = False

#PLAYER FUNCTION
def player(x,y):
    # POSITION OF THE PLAYER
    SCREEN.blit(PLAYER, (x, y))

#ALIEN FUNCTION
def alien(x,y, enem):
    # POSITION OF THE PLAYER
    SCREEN.blit(ALIEN[enem], (x, y))

#SHOOTBULLET FUNCTION
def shoot_bullet(x,y):
    global VISIBLE_BULLET
    VISIBLE_BULLET = True
    SCREEN.blit(BULLET,(x,y+10))

#DETECT COLLISION FUNCTION
def collision(x_1,y_1,x_2,y_2):
    calculation1 = math.pow(x_2 - x_1, 2)
    calculation2 = math.pow(y_2 - y_1, 2)
    distance = math.sqrt(calculation1 + calculation2)
    if distance < 27:
        return True
    else:
        return False

#SHOW SCORE FUNCTION
def show_score(x,y):
    score_text = my_font.render(f"Score: {SCORE} ", True, (255,255,255))
    SCREEN.blit(score_text, (x,y))

def show_high_score(x,y, score):
    high_score_text = my_font.render(f"High Score: {score} ", True, (255,255,255))
    SCREEN.blit(high_score_text, (x,y))

IS_RUNNING = True
GAME_OVER = False
ASKED_RESTART = False

while IS_RUNNING:
    SCREEN.blit(BACKGROUND,(0,0))
    #loop will repeat as long as the game is running and the user did not quit the game.
    for event in pygame.event.get():

        #CLOSE GAME IF USER CLICKS X
        if event.type == pygame.QUIT:
            IS_RUNNING = False

        # KEYBOARD CONTROLS
        if event.type == pygame.KEYDOWN and not GAME_OVER:
            #When the user presses a key, the player will move in that direction
            if event.key == pygame.K_LEFT:
                PLAYER_X_CHANGE = -1
            if event.key == pygame.K_RIGHT:
                PLAYER_X_CHANGE = 1
            if event.key == pygame.K_UP:
                PLAYER_Y_CHANGE = -1
            if event.key == pygame.K_DOWN:
                PLAYER_Y_CHANGE = 1
            if event.key == pygame.K_SPACE:
                if not VISIBLE_BULLET:
                    BULLET_SOUND = mixer.Sound('assets/shot.mp3')
                    BULLET_SOUND.set_volume(0.6)
                    BULLET_SOUND.play()
                    BULLET_X = PLAYER_X
                    BULLET_Y = PLAYER_Y
                    shoot_bullet(BULLET_X,BULLET_Y)
        #KEYBOARD RELEASE
        if event.type == pygame.KEYUP and not GAME_OVER:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                PLAYER_X_CHANGE = 0
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                PLAYER_Y_CHANGE = 0

    if not GAME_OVER:
        #MODIFY POSITION OF THE PLAYER
        PLAYER_X += PLAYER_X_CHANGE
        PLAYER_Y += PLAYER_Y_CHANGE

        #KEEP PLAYER ON SCREEN
        if PLAYER_X <= 0:
            PLAYER_X = 0
        elif PLAYER_X >= 736:
            PLAYER_X = 736
        if PLAYER_Y <= 0:
            PLAYER_Y = 0
        elif PLAYER_Y >= 536:
            PLAYER_Y = 536

        # MODIFY POSITION OF THE ALIEN
        for enemy in range(NUMBER_OF_ALIENS):
            # End game if alien reaches bottom OR touches player
            if ALIEN_Y[enemy] >= 536 or collision(ALIEN_X[enemy], ALIEN_Y[enemy], PLAYER_X, PLAYER_Y):
                GAME_OVER = True

                # Lock in high score at the moment the game ends
                HIGH_SCORE = max(SCORE, HIGH_SCORE)

                for i in range(NUMBER_OF_ALIENS):
                    ALIEN_Y[i] = 2000
                break

            ALIEN_X[enemy] += ALIEN_X_CHANGE[enemy]

            # KEEP ALIEN ON SCREEN
            if ALIEN_X[enemy] <= 0:
                ALIEN_X_CHANGE[enemy] = 0.4
                ALIEN_Y[enemy] += ALIEN_Y_CHANGE[enemy]
            elif ALIEN_X[enemy] >= 736:
                ALIEN_X_CHANGE[enemy] = -0.4
                ALIEN_Y[enemy] += ALIEN_Y_CHANGE[enemy]

            collision_result = collision(ALIEN_X[enemy], ALIEN_Y[enemy], BULLET_X, BULLET_Y)
            if collision_result:
                COLLISION_SOUND = mixer.Sound('assets/BOOM.mp3')
                COLLISION_SOUND.set_volume(0.8)
                COLLISION_SOUND.play()
                BULLET_X = PLAYER_X
                BULLET_Y = PLAYER_Y
                VISIBLE_BULLET = False
                SCORE += 100
                ALIEN_X2, ALIEN_Y2 = random_alien()
                ALIEN_X[enemy] = ALIEN_X2
                ALIEN_Y[enemy] = ALIEN_Y2

            alien(ALIEN_X[enemy], ALIEN_Y[enemy], enemy)

        #BULLET MOVEMENT
        #bullet disappears
        if BULLET_Y <= -64:
            BULLET_Y = PLAYER_Y
            VISIBLE_BULLET = False
        if VISIBLE_BULLET:
            shoot_bullet(BULLET_X,BULLET_Y)
            BULLET_Y -= BULLET_Y_CHANGE

    if GAME_OVER:
        final_game_text()

        if not ASKED_RESTART:
            ASKED_RESTART = True
            if end_game_prompt():
                reset_game_state()
                GAME_OVER = False
                ASKED_RESTART = False
            else:
                IS_RUNNING = False

    player(PLAYER_X, PLAYER_Y)
    show_score(text_x, text_y)
    HIGH_SCORE = max(SCORE, HIGH_SCORE)
    show_high_score(high_score_x, high_score_y, HIGH_SCORE)
    pygame.display.update()
