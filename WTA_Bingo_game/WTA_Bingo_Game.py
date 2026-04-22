"""WTA Bingo Game (pygame).

Flow:
- Title page: shows "WTA Bingo Game." -> SPACE enters the game
- Game page (1400x900), split left/right
  - Left: random BoardPiece name, background filled with selected color (color text NOT shown)
  - Right: digital timer + minute/second dials + Start/Stop/Restart/Exit
- Start begins countdown; Stop pauses; Resume continues; Restart resets to READY (and clears log)
- When timer hits 0 -> re-randomize left piece/color, reset timer to originally entered time
- Selection log: stores each selection. While PAUSED, "View Log" shows overlay. Restart clears log.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Callable, Optional

import pygame  # pylint: disable=no-member

# NEW: for generating a simple bell-like tone (no external sound file needed)
import math
import array


CAPTION = "WTA Bingo Game."
SCREEN_SIZE = (1400, 900)
LEFT_W = SCREEN_SIZE[0] // 2
RIGHT_W = SCREEN_SIZE[0] - LEFT_W

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
DARK = (25, 25, 25)
LIGHT = (210, 210, 210)

COLOR_MAP: dict[str, tuple[int, int, int]] = {
    "Red": (220, 40, 40),
    "Blue": (35, 90, 220),
    "Green": (40, 180, 90),
}

BOARD_OBJECTS = [
    {"BoardPiece": "Plain", "Colors": ["Red", "Blue", "Green"]},
    {"BoardPiece": "Dinosaurs", "Colors": ["Red", "Blue", "Green"]},
    {"BoardPiece": "Shape", "Colors": ["Red", "Blue", "Green"]},
]


def choose_text_color(bg_color: tuple[int, int, int]) -> tuple[int, int, int]:
    red, green, blue = bg_color
    brightness = 0.2126 * red + 0.7152 * green + 0.0722 * blue
    return BLACK if brightness > 140 else WHITE


def random_board_piece() -> tuple[str, str, tuple[int, int, int]]:
    obj = random.choice(BOARD_OBJECTS)
    piece = obj["BoardPiece"]
    color_name = random.choice(obj["Colors"])
    return piece, color_name, COLOR_MAP[color_name]


def clamp(n: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, n))


def format_mm_ss(total_seconds: int) -> str:
    total_seconds = max(0, int(total_seconds))
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return f"{minutes:02d}:{seconds:02d}"


def render_fit_single_line(
    text: str,
    font_name: str,
    start_size: int,
    min_size: int,
    color: tuple[int, int, int],
    max_width: int,
) -> tuple[pygame.Surface, pygame.font.Font]:
    size = start_size
    while size >= min_size:
        font = pygame.font.SysFont(font_name, size)
        surf = font.render(text, True, color)
        if surf.get_width() <= max_width:
            return surf, font
        size -= 2

    font = pygame.font.SysFont(font_name, min_size)
    surf = font.render(text, True, color)
    return surf, font


# NEW: generate an in-memory "bell" sound (so you don't need an asset file)
def make_bell_sound(
    *,
    sample_rate: int = 44100,
    duration_s: float = 0.35,
    volume: float = 0.35,
) -> Optional[pygame.mixer.Sound]:
    """Return a bell-like pygame Sound or None if mixer isn't available."""
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init(frequency=sample_rate, size=-16, channels=1)
    except pygame.error:
        return None

    n_samples = int(sample_rate * duration_s)

    # A few partials + fast decay to feel "bell-ish"
    freqs = (880.0, 1320.0, 1760.0)  # A5 + harmonics
    weights = (1.0, 0.45, 0.25)

    buf = array.array("h")
    for i in range(n_samples):
        t = i / sample_rate
        decay = math.exp(-10.0 * t)  # quick fade-out
        s = 0.0
        for f, w in zip(freqs, weights, strict=False):
            s += w * math.sin(2.0 * math.pi * f * t)
        s *= decay

        # convert to 16-bit signed PCM
        pcm = int(32767 * volume * s)
        pcm = max(-32768, min(32767, pcm))
        buf.append(pcm)

    return pygame.mixer.Sound(buffer=buf.tobytes())


@dataclass
class Button:
    rect: pygame.Rect
    label: str
    on_click: Callable[[], None]
    enabled: bool = True

    def handle_event(self, event: pygame.event.Event) -> None:
        if not self.enabled:
            return
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos):
            self.on_click()

    def draw(self, screen: pygame.Surface, font: pygame.font.Font) -> None:
        base = (70, 140, 240) if self.enabled else (90, 90, 90)
        hover = (95, 165, 255)
        color = base if not (self.enabled and self.rect.collidepoint(pygame.mouse.get_pos())) else hover

        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, (15, 15, 15), self.rect, width=2, border_radius=10)

        surf = font.render(self.label, True, WHITE if self.enabled else LIGHT)
        screen.blit(surf, surf.get_rect(center=self.rect.center))


@dataclass
class Spinner:
    """Single-value dial. Mouse wheel or click top/bottom half to change."""
    rect: pygame.Rect
    label: str
    value: int
    min_value: int = 0
    max_value: int = 59
    enabled: bool = True

    def increment(self, delta: int) -> None:
        if not self.enabled:
            return
        self.value = max(self.min_value, min(self.max_value, self.value + delta))

    def handle_event(self, event: pygame.event.Event) -> None:
        if not self.enabled:
            return

        if event.type == pygame.MOUSEWHEEL and self.rect.collidepoint(pygame.mouse.get_pos()):
            self.increment(event.y)

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos):
            self.increment(1 if event.pos[1] < self.rect.centery else -1)

    def draw(self, screen: pygame.Surface, ui_font: pygame.font.Font, value_font: pygame.font.Font) -> None:
        bg = (0, 0, 0) if self.enabled else (20, 20, 20)
        pygame.draw.rect(screen, bg, self.rect, border_radius=14)
        pygame.draw.rect(screen, (120, 120, 120), self.rect, width=2, border_radius=14)

        # Centered title
        label_surf = ui_font.render(self.label, True, LIGHT if self.enabled else (140, 140, 140))
        label_rect = label_surf.get_rect(center=(self.rect.centerx, self.rect.y + 28))
        screen.blit(label_surf, label_rect)

        # Single window
        window_rect = pygame.Rect(self.rect.x + 12, self.rect.y + 60, self.rect.w - 24, self.rect.h - 110)
        pygame.draw.rect(screen, (25, 25, 25), window_rect, border_radius=12)
        pygame.draw.rect(screen, (70, 70, 70), window_rect, width=2, border_radius=12)
        pygame.draw.rect(
            screen,
            (0, 230, 140) if self.enabled else (80, 80, 80),
            window_rect,
            width=2,
            border_radius=12,
        )

        val_surf = value_font.render(f"{self.value:02d}", True, WHITE if self.enabled else (170, 170, 170))
        screen.blit(val_surf, val_surf.get_rect(center=window_rect.center))

        hint = ui_font.render("Scroll", True, (140, 140, 140))
        hint_rect = hint.get_rect(center=(self.rect.centerx, self.rect.bottom - 22))
        screen.blit(hint, hint_rect)


def draw_title_screen(screen: pygame.Surface, title_font: pygame.font.Font, ui_font: pygame.font.Font) -> None:
    screen.fill(BLACK)
    title = title_font.render("WTA Bingo Game.", True, WHITE)
    screen.blit(title, title.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 - 60)))
    hint = ui_font.render("Press SPACE to start", True, (200, 200, 200))
    screen.blit(hint, hint.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 40)))


def draw_left_panel(
    screen: pygame.Surface,
    large_font_name: str,
    piece: Optional[str],
    color_name: Optional[str],
    color_rgb: tuple[int, int, int],
    started: bool,
) -> None:
    left_rect = pygame.Rect(0, 0, LEFT_W, SCREEN_SIZE[1])

    if started and piece and color_name:
        pygame.draw.rect(screen, color_rgb, left_rect)
        tc = choose_text_color(color_rgb)

        piece_surf, _ = render_fit_single_line(
            text=piece,
            font_name=large_font_name,
            start_size=84,
            min_size=34,
            color=tc,
            max_width=LEFT_W - 80,
        )
        screen.blit(piece_surf, piece_surf.get_rect(center=(LEFT_W // 2, SCREEN_SIZE[1] // 2)))
        return

    pygame.draw.rect(screen, (35, 35, 35), left_rect)
    msg = "Set time and press Start"
    msg_surf, _ = render_fit_single_line(
        text=msg,
        font_name=large_font_name,
        start_size=72,
        min_size=22,
        color=WHITE,
        max_width=LEFT_W - 80,
    )
    screen.blit(msg_surf, msg_surf.get_rect(center=(LEFT_W // 2, SCREEN_SIZE[1] // 2)))


def draw_right_panel(
    screen: pygame.Surface,
    ui_font: pygame.font.Font,
    big_font: pygame.font.Font,
    timer_text: str,
) -> None:
    right_rect = pygame.Rect(LEFT_W, 0, RIGHT_W, SCREEN_SIZE[1])
    pygame.draw.rect(screen, DARK, right_rect)

    # FIX: mismatched bracket in SCREEN_SIZE[1]
    pygame.draw.line(
        screen,
        (110, 110, 110),
        (LEFT_W, 0),
        (LEFT_W, SCREEN_SIZE[1]),
        width=3,
    )

    # Centered title
    label = ui_font.render("WTA Bingo", True, WHITE)
    screen.blit(label, label.get_rect(center=(LEFT_W + RIGHT_W // 2, 45)))

    timer_box = pygame.Rect(LEFT_W + 30, 85, RIGHT_W - 60, 140)
    pygame.draw.rect(screen, (10, 10, 10), timer_box, border_radius=14)
    pygame.draw.rect(screen, (90, 90, 90), timer_box, width=2, border_radius=14)

    timer_surf = big_font.render(timer_text, True, (0, 230, 140))
    screen.blit(timer_surf, timer_surf.get_rect(center=timer_box.center))


def start() -> None:
    pygame.init()
    pygame.font.init()

    # NEW: create bell sound once (safe even if mixer fails)
    bell_sound = make_bell_sound()

    screen = pygame.display.set_mode(SCREEN_SIZE)
    pygame.display.set_caption(CAPTION)
    clock = pygame.time.Clock()

    title_font = pygame.font.SysFont("comicsansms", 80)
    ui_font = pygame.font.SysFont("comicsansms", 28)
    big_font = pygame.font.SysFont("consolas", 100)
    dial_value_font = pygame.font.SysFont("consolas", 52)
    left_font_name = "comicsansms"

    state = "TITLE"

    minutes = 0
    seconds = 30

    initial_seconds: Optional[int] = None
    remaining_seconds: float = 0.0
    running = False
    paused = False

    piece: Optional[str] = None
    color_name: Optional[str] = None
    color_rgb: tuple[int, int, int] = (35, 35, 35)

    selection_log: list[str] = []
    show_log = False
    log_scroll_px = 0

    last_tick_ms = pygame.time.get_ticks()

    def stop_pause() -> None:
        nonlocal paused
        if running:
            paused = True

    def restart_game() -> None:
        """Reset everything to READY; user sets new time then presses Start. Clears log too."""
        nonlocal running, paused, initial_seconds, remaining_seconds
        nonlocal piece, color_name, color_rgb
        nonlocal selection_log, show_log, log_scroll_px

        running = False
        paused = False
        initial_seconds = None
        remaining_seconds = 0.0

        piece = None
        color_name = None
        color_rgb = (35, 35, 35)

        selection_log = []
        show_log = False
        log_scroll_px = 0

    def toggle_log_view() -> None:
        nonlocal show_log, log_scroll_px
        show_log = not show_log
        log_scroll_px = 0

    def start_or_resume() -> None:
        nonlocal running, paused, initial_seconds, remaining_seconds, show_log

        # Resume (and hide log + hide the button by leaving paused state)
        if running and paused:
            paused = False
            show_log = False
            return

        secs = total_time_seconds()
        if secs <= 0:
            return

        initial_seconds = secs
        remaining_seconds = float(initial_seconds)
        running = True
        paused = False
        show_log = False
        update_random_left()

    def update_random_left() -> None:
        nonlocal piece, color_name, color_rgb, selection_log
        piece, color_name, color_rgb = random_board_piece()
        selection_log.append(f"{len(selection_log) + 1:02d}. {piece} - {color_name}")

    def total_time_seconds() -> int:
        return int(minutes) * 60 + int(seconds)

    log_btn = Button(
        rect=pygame.Rect(LEFT_W + 30, 665, RIGHT_W - 60, 52),
        label="View Log",
        on_click=toggle_log_view,
        enabled=False,
    )

    # IMPORTANT: define is_running BEFORE defining exit_game(), and wire exit_btn directly.
    is_running = True

    def exit_game() -> None:
        nonlocal is_running
        is_running = False

    start_btn = Button(
        rect=pygame.Rect(LEFT_W + 30, 590, (RIGHT_W - 80) // 2, 60),
        label="Start",
        on_click=start_or_resume,
        enabled=True,
    )
    stop_btn = Button(
        rect=pygame.Rect(LEFT_W + 50 + (RIGHT_W - 80) // 2, 590, (RIGHT_W - 80) // 2, 60),
        label="Stop",
        on_click=stop_pause,
        enabled=False,
    )
    restart_btn = Button(
        rect=pygame.Rect(LEFT_W + 50 + (RIGHT_W - 80) // 2, 590, (RIGHT_W - 80) // 2, 60),
        label="Restart",
        on_click=restart_game,
        enabled=False,
    )
    exit_btn = Button(
        rect=pygame.Rect(LEFT_W + 30, SCREEN_SIZE[1] - 90, RIGHT_W - 60, 60),
        label="Exit",
        on_click=exit_game,
        enabled=True,
    )

    minute_spinner = Spinner(
        rect=pygame.Rect(LEFT_W + 30, 300, (RIGHT_W - 80) // 2, 250),
        label="Minutes",
        value=minutes,
    )
    second_spinner = Spinner(
        rect=pygame.Rect(LEFT_W + 50 + (RIGHT_W - 80) // 2, 300, (RIGHT_W - 80) // 2, 250),
        label="Seconds",
        value=seconds,
    )

    while is_running:
        now_ms = pygame.time.get_ticks()
        dt = (now_ms - last_tick_ms) / 1000.0
        last_tick_ms = now_ms
        dt = clamp(dt, 0.0, 0.25)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
                continue

            if state == "TITLE":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    state = "GAME"
                continue

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                show_log = False

            start_btn.handle_event(event)
            stop_btn.handle_event(event)
            restart_btn.handle_event(event)
            log_btn.handle_event(event)
            exit_btn.handle_event(event)

            minute_spinner.handle_event(event)
            second_spinner.handle_event(event)

            if show_log and event.type == pygame.MOUSEWHEEL:
                log_scroll_px = max(0, log_scroll_px + int(-event.y * 28))

        minutes = minute_spinner.value
        seconds = second_spinner.value

        if state == "GAME" and running and not paused:
            remaining_seconds -= dt
            if remaining_seconds <= 0:
                if initial_seconds is not None and initial_seconds > 0:
                    # NEW: bell sound on rollover to the next selection
                    if bell_sound is not None:
                        bell_sound.play()

                    update_random_left()
                    remaining_seconds = float(initial_seconds)

        can_adjust_time = (not running) or paused
        minute_spinner.enabled = can_adjust_time and (not show_log)
        second_spinner.enabled = can_adjust_time and (not show_log)

        if state == "GAME":
            if running and not paused:
                start_btn.enabled = False
                stop_btn.enabled = True
                restart_btn.enabled = False

                log_btn.enabled = False
                show_log = False

            elif running and paused:
                start_btn.enabled = True
                start_btn.label = "Resume"
                stop_btn.enabled = False
                restart_btn.enabled = True

                # View Log button only exists while paused
                log_btn.enabled = True
                log_btn.label = "Hide Log" if show_log else "View Log"

            else:
                start_btn.enabled = (total_time_seconds() > 0)
                start_btn.label = "Start"
                stop_btn.enabled = False
                restart_btn.enabled = False

                log_btn.enabled = False
                show_log = False

        if state == "TITLE":
            draw_title_screen(screen, title_font, ui_font)
            pygame.display.update()
            clock.tick(60)
            continue

        timer_display = format_mm_ss(int(remaining_seconds + 0.0001)) if running else format_mm_ss(total_time_seconds())

        draw_left_panel(
            screen=screen,
            large_font_name=left_font_name,
            piece=piece,
            color_name=color_name,
            color_rgb=color_rgb,
            started=running,
        )
        draw_right_panel(
            screen=screen,
            ui_font=ui_font,
            big_font=big_font,
            timer_text=timer_display,
        )

        minute_spinner.draw(screen, ui_font, dial_value_font)
        second_spinner.draw(screen, ui_font, dial_value_font)

        start_btn.draw(screen, ui_font)
        if running and paused:
            restart_btn.draw(screen, ui_font)
        else:
            stop_btn.draw(screen, ui_font)

        # Only draw the View Log button while paused
        if running and paused:
            log_btn.draw(screen, ui_font)

        status = "RUNNING" if (running and not paused) else ("PAUSED" if (running and paused) else "READY")
        status_surf = ui_font.render(f"Status: {status}", True, (190, 190, 190))
        screen.blit(status_surf, (LEFT_W + 30, 735))

        if show_log:
            overlay = pygame.Surface((RIGHT_W, SCREEN_SIZE[1]), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 170))
            screen.blit(overlay, (LEFT_W, 0))

            panel = pygame.Rect(LEFT_W + 30, 250, RIGHT_W - 60, 380)
            pygame.draw.rect(screen, (10, 10, 10), panel, border_radius=14)
            pygame.draw.rect(screen, (90, 90, 90), panel, width=2, border_radius=14)

            title = ui_font.render("Selections Log (ESC to close)", True, WHITE)
            screen.blit(title, (panel.x + 16, panel.y + 14))

            viewport = pygame.Rect(panel.x + 16, panel.y + 54, panel.w - 32, panel.h - 70)
            pygame.draw.rect(screen, (0, 0, 0), viewport, border_radius=10)

            old_clip = screen.get_clip()
            screen.set_clip(viewport)

            y = viewport.y + 10 - log_scroll_px
            for entry in selection_log:
                line = ui_font.render(entry, True, (220, 220, 220))
                screen.blit(line, (viewport.x + 10, y))
                y += 28

            screen.set_clip(old_clip)

            # "Scroll to view more" removed per request

        exit_btn.draw(screen, ui_font)

        pygame.display.update()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    start()