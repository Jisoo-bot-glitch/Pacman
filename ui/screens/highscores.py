"""Highscores screen: the top 10 with names"""

import pygame

from data.highscore import Score
from ui.screens.common import QUIT, Fonts, wait_back

EXIT = 'exit'
MENU = 'menu'


def score_lines(scores: list[Score]) -> list[str]:
    """Make one text line per score, with its rank

    Args:
        scores: the top 10, best first

    Returns:
        the lines to show
    """
    if len(scores) == 0:
        return ['No highscores yet', 'Play a game to be the first!']
    lines = []
    rank = 1
    for line in scores:
        lines.append(f'{rank:>2}. {line.name:<10} {line.score:>7}')
        rank += 1
    return lines


def run_highscores(window: pygame.Surface, clock: pygame.time.Clock,
                   fonts: Fonts, scores: list[Score]) -> str:
    """Show the top 10 until Enter or Escape

    Args:
        window: the window surface,
        clock: clock to limit the frame rate,
        fonts: loaded fonts,
        scores: the top 10, best first

    Returns:
        MENU, or EXIT if the window closes
    """
    if wait_back(window, clock, fonts, 'Highscores',
                 score_lines(scores)) == QUIT:
        return EXIT
    return MENU
