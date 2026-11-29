"""Main menu: start, highscores, instructions, exit"""

import pygame

from ui.screens.common import BACK, QUIT, Fonts, choose

PLAY = 'play'
HIGHSCORES = 'highscores'
INSTRUCTIONS = 'instructions'
EXIT = 'exit'

OPTIONS = ['Start Game', 'View Highscores', 'Instructions', 'Exit']
RESULTS = [PLAY, HIGHSCORES, INSTRUCTIONS, EXIT]


def run_menu(window: pygame.Surface, clock: pygame.time.Clock,
             fonts: Fonts) -> str:
    """Show the main menu until the player picks something

    Escape in the main menu does nothing, so nobody quits by mistake.

    Args:
        window: the window surface,
        clock: clock to limit the frame rate,
        fonts: loaded fonts

    Returns:
        PLAY, HIGHSCORES, INSTRUCTIONS or EXIT
    """
    while True:
        index = choose(window, clock, fonts, 'Chataigne Pacman', OPTIONS)
        if index == QUIT:
            return EXIT
        if index != BACK:
            return RESULTS[index]
