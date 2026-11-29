"""Game over and victory screen, with the name input"""

import pygame

from data.highscore import MAX_NAME, is_valid_name
from ui.screens.common import (BACKGROUND, FPS, HINT, SELECTED, TEXT,
                               TITLE, Fonts, draw_center, is_enter)

SKIP = ''


def _can_add(name: str, char: str) -> bool:
    """Check if a typed character can go in the name

    Args:
        name: name typed so far,
        char: the new character

    Returns:
        True if the name stays valid with it
    """
    if len(name) >= MAX_NAME:
        return False
    if char == ' ':
        return True
    return char.isascii() and char.isalnum()


def run_end_screen(window: pygame.Surface, clock: pygame.time.Clock,
                   fonts: Fonts, won: bool, score: int) -> str | None:
    """Show the final score and ask the player name

    Args:
        window: the window surface,
        clock: clock to limit the frame rate,
        fonts: loaded fonts,
        won: True for the victory screen, False for game over,
        score: final score

    Returns:
        the name to save, SKIP if Escape, None if the window closes
    """
    name = ''
    error = ''
    if won:
        title = 'You win!'
        message = 'Congratulations, all levels done!'
    else:
        title = 'Game over'
        message = 'The cats got you this time'
    pygame.key.start_text_input()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.TEXTINPUT:
                for char in event.text:
                    if _can_add(name, char):
                        name += char
                error = ''
            elif is_enter(event):
                if is_valid_name(name):
                    return name.strip()
                error = 'Name: 1 to 10 letters, digits or spaces'
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif event.key == pygame.K_ESCAPE:
                    return SKIP
        window.fill(BACKGROUND)
        top = window.get_height() // 5
        draw_center(window, fonts['big'], title, top, TITLE)
        y = top + fonts['big'].get_linesize() + 10
        draw_center(window, fonts['small'], message, y, TEXT)
        y += fonts['small'].get_linesize() + 20
        draw_center(window, fonts['normal'], f'Score: {score}', y, TEXT)
        y += fonts['normal'].get_linesize() + 30
        draw_center(window, fonts['small'], 'Your name:', y, TEXT)
        y += fonts['small'].get_linesize() + 5
        draw_center(window, fonts['normal'], name + '_', y, SELECTED)
        y += fonts['normal'].get_linesize() + 10
        draw_center(window, fonts['small'], error, y, SELECTED)
        draw_center(window, fonts['small'], 'Enter to save   Esc to skip',
                    window.get_height() - 40, HINT)
        pygame.display.flip()
        clock.tick(FPS)
