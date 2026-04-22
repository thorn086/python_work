"""WTA background/label game (pygame).

Flow:
- Show title screen "WTA GAME"
- SPACE starts round
- SPACE during round picks a new random background and label
- ENTER ends round and asks to play again (Y/N)
"""
# Pygame is a C-extension; pylint often can't introspect members/constants like
# pygame.QUIT, pygame.K_SPACE, pygame.init, etc.
# This disables those false positives for this file.
# pylint: disable=no-member

import random
import pygame  #pylint: disable=no-member


CAPTION = "WTA GAME"
SCREEN_SIZE = (1500, 900)

BG_COLORS = [
    (255, 0, 0),      # red
    (0, 0, 255),      # blue
    (0, 255, 0),      # green
    (255, 255, 0),    # yellow
    (255, 255, 255),  # white
    (0, 0, 0),        # black
]
LABELS = ["Dinosaur", "Plain", "Shape"]


def _choose_text_color(bg_color: tuple[int, int, int]) -> tuple[int, int, int]:
    """Return black/white text color for readability based on background brightness."""
    red, green, blue = bg_color
    brightness = 0.2126 * red + 0.7152 * green + 0.0722 * blue
    return (0, 0, 0) if brightness > 140 else (255, 255, 255)


def random_game_piece(
    screen_size: tuple[int, int],
    label_font: pygame.font.Font,
) -> tuple[pygame.Surface, str]:
    """Create a random background Surface with a randomly selected label rendered on it."""
    background_color = random.choice(BG_COLORS)
    label = random.choice(LABELS)

    background = pygame.Surface(screen_size).convert()
    background.fill(background_color)

    text_color = _choose_text_color(background_color)
    text_surf = label_font.render(label, True, text_color)
    text_rect = text_surf.get_rect(center=(screen_size[0] // 2, screen_size[1] // 2))
    background.blit(text_surf, text_rect)

    return background, label


def _draw_start_screen(
    screen: pygame.Surface,
    title_font: pygame.font.Font,
    ui_font: pygame.font.Font,
) -> None:
    """Draw the initial title screen."""
    screen.fill((0, 0, 0))

    title_surf = title_font.render(CAPTION, True, (255, 255, 255))
    title_rect = title_surf.get_rect(
        center=(screen.get_width() // 2, screen.get_height() // 2 - 60),
    )
    screen.blit(title_surf, title_rect)

    hint_surf = ui_font.render("Press SPACE to start", True, (200, 200, 200))
    hint_rect = hint_surf.get_rect(
        center=(screen.get_width() // 2, screen.get_height() // 2 + 40),
    )
    screen.blit(hint_surf, hint_rect)


def _wait_for_space_to_start(screen: pygame.Surface, clock: pygame.time.Clock) -> bool:
    """Block on the title screen until SPACE starts or the user quits. Returns False to exit."""
    title_font = pygame.font.SysFont("comicsansms", 96)
    ui_font = pygame.font.SysFont("comicsansms", 40)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                return True

        _draw_start_screen(screen, title_font, ui_font)
        pygame.display.update()
        clock.tick(60)


def _play_round(screen: pygame.Surface, clock: pygame.time.Clock) -> tuple[bool, pygame.Surface]:
    """Play one round until ENTER ends it or the user quits.

    Returns:
      (True, last_background) if the user ended the round with ENTER
      (False, last_background) if the user quit/closed the window
    """
    label_font = pygame.font.SysFont("comicsansms", 72)
    ui_font = pygame.font.SysFont("comicsansms", 40)

    background, label = random_game_piece(screen.get_size(), label_font)
    pygame.display.set_caption(f"{CAPTION} - {label}")

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False, background

            if event.type != pygame.KEYDOWN:
                continue

            if event.key == pygame.K_SPACE:
                background, label = random_game_piece(screen.get_size(), label_font)
                pygame.display.set_caption(f"{CAPTION} - {label}")

            if event.key == pygame.K_RETURN:
                return True, background

        screen.blit(background, (0, 0))
        hint_surf = ui_font.render(
            "SPACE = new background    ENTER = end",
            True,
            (255, 255, 255),
        )
        screen.blit(hint_surf, (20, 20))

        pygame.display.update()
        clock.tick(60)


def _prompt_play_again(
    screen: pygame.Surface,
    clock: pygame.time.Clock,
    background: pygame.Surface,
) -> bool:
    """Ask if a user wants to play again. Returns True for Y, False for N/quit."""
    ui_font = pygame.font.SysFont("comicsansms", 40)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type != pygame.KEYDOWN:
                continue

            if event.key == pygame.K_y:
                pygame.display.set_caption(CAPTION)
                return True

            if event.key == pygame.K_n:
                return False

        screen.blit(background, (0, 0))
        prompt_surf = ui_font.render(
            "Play again? (Y = yes, N = no)",
            True,
            (255, 255, 255),
        )
        prompt_rect = prompt_surf.get_rect(
            center=(screen.get_width() // 2, screen.get_height() // 2 + 120),
        )
        screen.blit(prompt_surf, prompt_rect)

        pygame.display.update()
        clock.tick(60)


def start() -> None:
    """Entry point for the WTA game UI."""
    pygame.init()
    pygame.font.init()

    screen = pygame.display.set_mode(SCREEN_SIZE)
    pygame.display.set_caption(CAPTION)

    clock = pygame.time.Clock()

    is_running = True
    while is_running:
        if not _wait_for_space_to_start(screen, clock):
            break

        finished_round, last_background = _play_round(screen, clock)
        if not finished_round:
            break

        is_running = _prompt_play_again(screen, clock, last_background)

    pygame.quit()


if __name__ == "__main__":
    start()
