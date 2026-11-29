"""Turn keyboard events into game actions"""

import pygame

from game.actions import Action

GAME_KEYS = {
    pygame.K_UP: Action.UP,
    pygame.K_w: Action.UP,
    pygame.K_DOWN: Action.DOWN,
    pygame.K_s: Action.DOWN,
    pygame.K_LEFT: Action.LEFT,
    pygame.K_a: Action.LEFT,
    pygame.K_RIGHT: Action.RIGHT,
    pygame.K_d: Action.RIGHT,
    pygame.K_p: Action.PAUSE,
    pygame.K_ESCAPE: Action.PAUSE,
    pygame.K_1: Action.CHEAT_INVINCIBLE,
    pygame.K_2: Action.CHEAT_SKIP_LEVEL,
    pygame.K_3: Action.CHEAT_FREEZE,
    pygame.K_4: Action.CHEAT_LIFE_EXTRA,
    pygame.K_5: Action.CHEAT_SPEED,
}


def game_actions(events: list[pygame.event.Event]) -> list[Action]:
    """Find the actions in this frame's key presses

    Only KEYDOWN is used: the player keeps going in the last direction
    until a wall, like in the real Pac-Man.

    Args:
        events: events from pygame.event.get()

    Returns:
        the actions, in the order the keys were pressed
    """
    actions = []
    for event in events:
        if event.type == pygame.KEYDOWN and event.key in GAME_KEYS:
            actions.append(GAME_KEYS[event.key])
    return actions
