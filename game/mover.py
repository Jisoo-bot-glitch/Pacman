"""Base class for everything that walks in the maze: the rabbit and the cats"""

from game.grid import DIRECTIONS, Position, can_move

NO_DIRECTION = 0


class Mover:
    """Something that moves one cell at a time and never crosses a wall

    The wall rule lives here once. Player and Ghost inherit it, so both
    follow exactly the same rule.

    Attributes:
        pos: current cell as (x, y),
        direction: where it goes now (N, E, S, W or NO_DIRECTION),
        speed: cells per second
    """

    def __init__(self, pos: Position, speed: float) -> None:
        """Create a mover on a cell, not moving

        Args:
            pos: start cell as (x, y),
            speed: cells per second
        """
        self.pos: Position = pos
        self.direction: int = NO_DIRECTION
        self.speed: float = speed
        self._move_timer: float = 0.0

    def can_go(self, maze: list[list[int]], direction: int) -> bool:
        """Check the wall rule: is there no wall on this side of the cell

        Args:
            maze: the grid, read as maze[y][x],
            direction: N, E, S or W from game.grid

        Returns:
            True if the mover can go that way
        """
        if direction not in DIRECTIONS:
            return False
        x, y = self.pos
        return can_move(maze, x, y, direction)

    def step(self) -> None:
        """Move one cell in the current direction

        Call can_go() first: step() does not check the walls.
        """
        if self.direction not in DIRECTIONS:
            return
        dx, dy = DIRECTIONS[self.direction]
        x, y = self.pos
        self.pos = (x + dx, y + dy)
