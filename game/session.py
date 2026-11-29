"""Score, lives, level and timer of the current game"""

from dataclasses import dataclass


@dataclass
class Session:
    """State of one game, kept between levels

    Attributes:
        score: current score, never goes down,
        lives: lives left,
        level: current level number, starting at 1,
        time_left: seconds left for the current level
    """

    score: int = 0
    lives: int = 3
    level: int = 1
    time_left: float = 90.0

    def add_score(self, points: int) -> None:
        """Add points, zero or negative points are ignored

        Args:
            points: points to add
        """
        if points > 0:
            self.score += points

    def lose_life(self) -> None:
        """Remove one life, never below zero"""
        self.lives = max(0, self.lives - 1)

    def is_game_over(self) -> bool:
        """Check if there are no lives left

        Returns:
            True when lives is 0
        """
        return self.lives == 0
