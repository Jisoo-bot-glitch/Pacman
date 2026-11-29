"""Draw the HUD bar above the maze: score, lives, level, time and title."""

import pygame

from game.session import Session
from ui.game_view import MARGIN

TEXT_COLOR = (255, 255, 255)
TITLE_COLOR = (255, 215, 0)
CHEAT_COLOR = (255, 80, 80)
TITLE = "Chataigne Pacman"
COLUMN2_X = 170
ROW1_Y = 12
ROW2_Y = 38
TITLE_Y = 6
GAP = 16


def draw_hud(screen: pygame.Surface, session: Session,
             font: pygame.font.Font, title_font: pygame.font.Font,
             cheat: str = "") -> None:
    """Draw score, lives, level and time on the left, and a big title.

    When a cheat is on, its name is shown under the title.

    Args:
        screen: The window surface to draw on.
        session: Score, lives, level and time left of the game.
        font: Small font for the four values and the cheat.
        title_font: Big font for the title.
        cheat: Name of the cheat that is on, or "" when none.
    """
    score = font.render(f"Score: {session.score}", True, TEXT_COLOR)
    screen.blit(score, (MARGIN, ROW1_Y))

    lives = font.render(f"Lives: {session.lives}", True, TEXT_COLOR)
    screen.blit(lives, (MARGIN, ROW2_Y))

    level = font.render(f"Level: {session.level}", True, TEXT_COLOR)
    screen.blit(level, (COLUMN2_X, ROW1_Y))

    time = font.render(f"Time: {int(session.time_left)}", True, TEXT_COLOR)
    screen.blit(time, (COLUMN2_X, ROW2_Y))

    right = screen.get_width() - MARGIN
    column2_end = COLUMN2_X + max(level.get_width(), time.get_width()) + GAP

    title = title_font.render(TITLE, True, TITLE_COLOR)
    if right - title.get_width() < column2_end:
        title = font.render(TITLE, True, TITLE_COLOR)
    screen.blit(title, (right - title.get_width(), TITLE_Y))

    if cheat:
        text = font.render(f"Cheat: {cheat.lower()}", True, CHEAT_COLOR)
        y = TITLE_Y + title.get_height()
        screen.blit(text, (right - text.get_width(), y))
