"""Cheat mode for the peer review: what is switched on"""

from dataclasses import dataclass

SPEED_FACTOR = 2.0


@dataclass
class Cheats:
    """Cheats that stay on until pressed again

    Level skip and extra life are done once, so they are not here.

    Attributes:
        invincible: ghosts can't catch the player,
        freeze: ghosts don't move,
        fast: the player moves SPEED_FACTOR times faster,
        used: a cheat was pressed in this game, CHEAT stays on screen
    """

    invincible: bool = False
    freeze: bool = False
    fast: bool = False
    used: bool = False

    def is_on(self) -> bool:
        """Check if a cheat was used in this game, to show CHEAT

        Returns:
            True if any cheat was pressed at least once
        """
        return self.used or self.invincible or self.freeze or self.fast

    def speed_factor(self) -> float:
        """Return how much faster the player moves

        Returns:
            SPEED_FACTOR when fast is on, 1.0 otherwise
        """
        if self.fast:
            return SPEED_FACTOR
        return 1.0
