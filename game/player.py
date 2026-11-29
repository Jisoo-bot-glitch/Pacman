"""The rabbit: position, direction and movement on the grid"""

from game.grid import DIRECTIONS, Position, can_move

NO_DIRECTION = 0


class Player:
    """The player, moving one cell at a time

    Attributes:
        start: cell where the player comes back after losing a life,
        pos: current cell as (x, y),
        direction: where the player goes now (N, E, S, W or NO_DIRECTION),
        next_direction: last direction asked by the player, used as
            soon as there is no wall that way,
        speed: cells per second
    """

    def __init__(self, start: Position, speed: float = 6.0) -> None:
        """Create the player on its start cell, not moving

        Args:
            start: start cell as (x, y),
            speed: cells per second
        """
        self.start: Position = start
        self.pos: Position = start
        self.direction: int = NO_DIRECTION
        self.next_direction: int = NO_DIRECTION
        self.speed: float = speed
        self._move_timer: float = 0.0

    def set_direction(self, direction: int) -> None:
        """Remember the direction asked by the player

        Args:
            direction: N, E, S or W from game.grid
        """
        self.next_direction = direction

    def update(self, maze: list[list[int]], dt: float) -> None:
        """Move one cell when enough time has passed

        Time is collected in _move_timer. When it reaches one step
        (1 / speed seconds), the player turns to next_direction if
        there is no wall that way, then moves one cell if it can.
        Blocked by a wall - the player waits, the timer does not grow.

        Args:
            maze: the grid, read as maze[y][x],
            dt: seconds since the last frame
        """
        if self.speed <= 0:
            return
        step_time = 1 / self.speed
        self._move_timer += dt
        if self._move_timer < step_time:
            return
        x, y = self.pos
        if self.next_direction != NO_DIRECTION:
            if can_move(maze, x, y, self.next_direction):
                self.direction = self.next_direction
        if self.direction == NO_DIRECTION:
            self._move_timer = step_time
            return
        if not can_move(maze, x, y, self.direction):
            self._move_timer = step_time
            return
        dx, dy = DIRECTIONS[self.direction]
        self.pos = (x + dx, y + dy)
        self._move_timer -= step_time

    def respawn(self) -> None:
        """Put the player back on its start cell, not moving"""
        self.pos = self.start
        self.direction = NO_DIRECTION
        self.next_direction = NO_DIRECTION
        self._move_timer = 0.0
