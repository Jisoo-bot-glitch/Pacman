"""Instructions screen: controls and rules"""

import pygame

from ui.screens.common import QUIT, Fonts, wait_back

EXIT = 'exit'
MENU = 'menu'

LINES = [
    'Eat all the leaves to finish the level',
    'Avoid the cats, they cost you a life',
    'Eat a carrot: cats turn blue, eat them!',
    '',
    'Arrows or WASD   move',
    'P or Esc         pause',
    '',
    'Leaf +10   Carrot +50   Blue cat +200',
    '10 levels, 90 seconds each',
    'Time up: you lose a life',
    '',
    'Cheat modes, one at a time:',
    '1 invincible  3 freeze cats  5 speed',
    '2 skip level  4 extra life',
]


def run_instructions(window: pygame.Surface, clock: pygame.time.Clock,
                     fonts: Fonts) -> str:
    """Show the controls and rules until Enter or Escape

    Args:
        window: the window surface,
        clock: clock to limit the frame rate,
        fonts: loaded fonts

    Returns:
        MENU, or EXIT if the window closes
    """
    if wait_back(window, clock, fonts, 'Instructions', LINES) == QUIT:
        return EXIT
    return MENU
