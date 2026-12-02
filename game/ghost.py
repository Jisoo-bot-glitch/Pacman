"""Ghost data and state changes."""

from game.grid import E, N, S, W, Position
from game.ghost_ai import next_step, run_away_step
from game.mover import Mover

CHASE = "chase"
FRIGHTENED = "frightened"
EATEN = "eaten"
BLINK_TIME = 2.0


class Ghost(Mover):
    """One ghost: a Mover that chases the rabbit or runs away from it.

    Inherits pos, direction, speed, can_go() (the wall rule) and step()
    from Mover. Adds its name, its spawn corner, its state and timers.

    Attributes:
        name: "red", "pink", "cyan" or "orange",
        spawn: corner cell where it starts and comes back after being eaten,
        state: CHASE, FRIGHTENED or EATEN,
        frightened_speed: cells per second when frightened,
        frightened_time: seconds it stays frightened,
        respawn_time: seconds before an eaten ghost comes back,
        state_timer: seconds left in the current state
    """

    def __init__(self, name: str,
                 pos: Position,
                 speed: float = 5.0,
                 frightened_speed: float = 3.0,
                 frightened_time: float = 7.0,
                 respawn_time: float = 5.0) -> None:
        """Create a ghost at its spawn corner, chasing.

        Args:
            name: Ghost name ("red", "pink", "cyan" or "orange").
            pos: Spawn cell as (x, y).
            speed: Cells per second when chasing.
            frightened_speed: Cells per second when frightened.
            frightened_time: Seconds a ghost stays frightened.
            respawn_time: Seconds before an eaten ghost comes back.
        """
        super().__init__(pos, speed)
        self.direction = W
        self.name = name
        self.spawn = pos
        self.state = CHASE
        self.frightened_speed = frightened_speed
        self.frightened_time = frightened_time
        self.respawn_time = respawn_time
        self.state_timer = 0.0

    @property
    def is_blinking(self) -> bool:
        """True in the last BLINK_TIME seconds of being frightened.

        game_view uses it to switch between the blue and white sprite.
        """
        return self.state == FRIGHTENED and self.state_timer <= BLINK_TIME

    def update(self, maze: list[list[int]], target: Position,
               dt: float) -> None:
        """Move one cell toward target when enough time has passed.

        Time is collected in _move_timer. Each time it reaches one step
        (1 / speed seconds), the AI picks the next cell, the ghost turns
        that way, and moves only if can_go() (the wall rule from Mover)
        allows it. The step is taken out of the timer, so the leftover
        time is kept.
        A speed of 0 or less means the ghost does not move.
        After moving, direction is set to the way the ghost went.
        If it did not move, direction stays the same.
        A frightened ghost runs away from target instead of chasing it.

        Args:
            maze: The maze grid, read as maze[y][x].
            target: The cell to move toward.
            dt: Seconds since the last frame.
        """
        if self.state != CHASE:
            self.state_timer -= dt
            if self.state_timer <= 0:
                if self.state == EATEN:
                    self.pos = self.spawn
                self.state = CHASE
                self.state_timer = 0.0
                self._move_timer = 0.0
        if self.state == EATEN:
            return
        if self.state == FRIGHTENED:
            speed = self.frightened_speed
        else:
            speed = self.speed
        if speed <= 0:
            return
        self._move_timer += dt
        step_time = 1 / speed
        if self._move_timer >= step_time:
            self._move_timer -= step_time
            old_x, old_y = self.pos
            if self.state == FRIGHTENED:
                cell = run_away_step(maze, self.pos, target)
            else:
                cell = next_step(maze, self.pos, target)
            x, y = self.pos
            new_x, new_y = cell
            if new_x > x:
                self.direction = E
            elif new_x < x:
                self.direction = W
            elif new_y > y:
                self.direction = S
            elif new_y < y:
                self.direction = N
            else:
                return
            if self.can_go(maze, self.direction):
                self.step()

    def frighten(self) -> None:
        """Make the ghost frightened (the player ate a super-pacgum).

        The timer starts again from frightened_time, even if the ghost
        was already frightened. An eaten ghost is not affected.
        """
        if self.state == EATEN:
            return
        self.state = FRIGHTENED
        self.state_timer = self.frightened_time

    def get_eaten(self) -> None:
        """Send a frightened ghost home (the player ate it).

        Only a frightened ghost can be eaten. It disappears for
        respawn_time seconds, then comes back at its spawn corner.
        """
        if self.state != FRIGHTENED:
            return
        self.state = EATEN
        self.state_timer = self.respawn_time
