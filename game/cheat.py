"""Cheat mode for the peer review: only one mode is on at a time"""

from dataclasses import dataclass

NO_CHEAT = ''
INVINCIBLE = 'INVINCIBLE'
FREEZE = 'FREEZE'
SPEED = 'SPEED'

SPEED_FACTOR = 2.0


@dataclass
class Cheats:
    """The cheat mode that is on right now

    Only one mode at a time, so the evaluator always knows which one
    works. Its name is shown in the HUD. Level skip and extra life are
    done once, so they are not modes.

    Attributes:
        mode: NO_CHEAT, INVINCIBLE, FREEZE or SPEED
    """

    mode: str = NO_CHEAT

    def switch(self, mode: str) -> None:
        """Turn a mode on, or off if it is already on

        Turning a new mode on turns the old one off.

        Args:
            mode: INVINCIBLE, FREEZE or SPEED
        """
        if self.mode == mode:
            self.mode = NO_CHEAT
        else:
            self.mode = mode

    def is_invincible(self) -> bool:
        """Check if ghosts can't catch the player

        Returns:
            True when INVINCIBLE is on
        """
        return self.mode == INVINCIBLE

    def is_frozen(self) -> bool:
        """Check if ghosts don't move

        Returns:
            True when FREEZE is on
        """
        return self.mode == FREEZE

    def speed_factor(self) -> float:
        """Return how much faster the player moves

        Returns:
            SPEED_FACTOR when SPEED is on, 1.0 otherwise
        """
        if self.mode == SPEED:
            return SPEED_FACTOR
        return 1.0
