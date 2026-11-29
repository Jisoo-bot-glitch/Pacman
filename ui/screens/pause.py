"""Pause menu: resume or go back to the main menu"""

import pygame

from ui.screens.common import QUIT, Fonts, choose

RESUME = 'resume'
MENU = 'menu'
EXIT = 'exit'

DARK = (0, 0, 0, 150)


def run_pause(window: pygame.Surface, clock: pygame.time.Clock,
              fonts: Fonts) -> str:
    """Show the pause menu over the game, darker

    Escape or P resumes, like they paused.

    Args:
        window: the window surface, still showing the game,
        clock: clock to limit the frame rate,
        fonts: loaded fonts

    Returns:
        RESUME, MENU or EXIT
    """
    background = window.copy()
    shade = pygame.Surface(window.get_size(), pygame.SRCALPHA)
    shade.fill(DARK)
    background.blit(shade, (0, 0))
    index = choose(window, clock, fonts, 'Pause',
                   ['Resume', 'Main menu'], background)
    if index == QUIT:
        return EXIT
    if index == 1:
        return MENU
    return RESUME
