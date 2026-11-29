"""One game: levels, player, ghosts, rules and cheats together"""

import logging

from data.config import Config
from game.actions import Action
from game.cheat import Cheats
from game.ghost import CHASE, FRIGHTENED, Ghost
from game.grid import E, N, S, W, Position
from game.level import GHOST_NAMES, build_level
from game.maze_loader import load_maze
from game.player import Player
from game.rules import eat_at, level_won, seed_for_level, touching
from game.session import Session

logger = logging.getLogger(__name__)

PLAYING = 'playing'
WON = 'won'
LOST = 'lost'

MOVES = {
    Action.UP: N,
    Action.DOWN: S,
    Action.LEFT: W,
    Action.RIGHT: E,
}


class Game:
    """The whole game, from level 1 to the end

    app.py calls handle_action() for each key and update() each frame.
    draw() from ui/game_view.py reads maze, player, ghosts, pacgums and
    super_pacgums, so these names must not change.

    Attributes:
        config: checked settings,
        session: score, lives, level number and time left,
        cheats: cheats switched on,
        state: PLAYING, WON or LOST,
        maze: grid of the current level, read as maze[y][x],
        player: the rabbit,
        ghosts: the 4 cats,
        pacgums: cells with a small pacgum,
        super_pacgums: cells with a carrot

    Raises:
        MazeError: from load_maze, if no maze can be made
    """

    def __init__(self, config: Config) -> None:
        """Start a new game on level 1

        Args:
            config: checked settings
        """
        self.config = config
        self.session = Session(lives=config.lives,
                               time_left=config.level_max_time)
        self.cheats = Cheats()
        self.state = PLAYING
        self.maze: list[list[int]] = []
        self.player = Player((0, 0), config.player_speed)
        self.ghosts: list[Ghost] = []
        self.pacgums: set[Position] = set()
        self.super_pacgums: set[Position] = set()
        self._corners: list[Position] = []
        self._start_level()

    def _start_level(self) -> None:
        """Make the maze of session.level and place everything"""
        number = self.session.level
        level_config = self.config.levels[number - 1]
        seed = seed_for_level(number, self.config.seed)
        self.maze = load_maze(level_config, seed)
        level = build_level(self.maze)
        self.player = Player(level.start, self.config.player_speed)
        self.pacgums = level.pacgums
        self.super_pacgums = level.super_pacgums
        self._corners = level.corners
        self._reset_ghosts()
        self.session.time_left = self.config.level_max_time
        logger.info('level %d started (%dx%d)', number,
                    len(self.maze[0]), len(self.maze))

    def _reset_ghosts(self) -> None:
        """Put the 4 ghosts back in their corners, chasing"""
        self.ghosts = []
        for i in range(len(GHOST_NAMES)):
            ghost = Ghost(GHOST_NAMES[i], self._corners[i],
                          speed=self.config.ghost_speed,
                          frightened_speed=self.config.frightened_ghost_speed,
                          frightened_time=self.config.frightened_time,
                          respawn_time=self.config.ghost_respawn_time)
            self.ghosts.append(ghost)

    def _next_level(self) -> None:
        """Go to the next level, or win if it was the last one"""
        if self.session.level >= len(self.config.levels):
            self.state = WON
            return
        self.session.level += 1
        self._start_level()

    def _lose_life(self) -> None:
        """Remove a life, then end the game or start again from the center"""
        self.session.lose_life()
        if self.session.is_game_over():
            self.state = LOST
            return
        self.player.respawn()
        self._reset_ghosts()

    def handle_action(self, action: Action) -> None:
        """Do what the player asked with one key

        Args:
            action: the action from input.py
        """
        if self.state != PLAYING:
            return
        if action in MOVES:
            self.player.set_direction(MOVES[action])
            return
        if action == Action.CHEAT_INVINCIBLE:
            self.cheats.invincible = not self.cheats.invincible
        elif action == Action.CHEAT_FREEZE:
            self.cheats.freeze = not self.cheats.freeze
        elif action == Action.CHEAT_SPEED:
            self.cheats.fast = not self.cheats.fast
        elif action == Action.CHEAT_LIFE_EXTRA:
            self.session.lives += 1
        elif action == Action.CHEAT_SKIP_LEVEL:
            self.cheats.used = True
            self._next_level()
            return
        else:
            return
        self.cheats.used = True

    def update(self, dt: float) -> None:
        """Play one frame: timer, moves, eating, ghosts, end of level

        Args:
            dt: seconds since the last frame
        """
        if self.state != PLAYING:
            return
        self.session.time_left -= dt
        if self.session.time_left <= 0:
            logger.info('time is up, one life lost')
            self.session.time_left = self.config.level_max_time
            self._lose_life()
            return
        player_old = self.player.pos
        self.player.speed = (self.config.player_speed
                             * self.cheats.speed_factor())
        self.player.update(self.maze, dt)
        self._eat()
        ghosts_old = []
        for ghost in self.ghosts:
            ghosts_old.append(ghost.pos)
        if not self.cheats.freeze:
            for ghost in self.ghosts:
                ghost.update(self.maze, self.player.pos, dt)
        if self._check_ghosts(player_old, ghosts_old):
            return
        if level_won(self.pacgums):
            self._next_level()

    def _eat(self) -> None:
        """Eat the pacgum or carrot under the player"""
        points, ate_carrot = eat_at(self.player.pos, self.pacgums,
                                    self.super_pacgums,
                                    self.config.points_per_pacgum,
                                    self.config.points_per_super_pacgum)
        self.session.add_score(points)
        if ate_carrot:
            for ghost in self.ghosts:
                ghost.frighten()

    def _check_ghosts(self, player_old: Position,
                      ghosts_old: list[Position]) -> bool:
        """Eat frightened ghosts, lose a life on a chasing one

        Args:
            player_old: player cell before this frame,
            ghosts_old: ghost cells before this frame, same order

        Returns:
            True if a life was lost, the frame must stop here
        """
        for i in range(len(self.ghosts)):
            ghost = self.ghosts[i]
            if not touching(player_old, self.player.pos,
                            ghosts_old[i], ghost.pos):
                continue
            if ghost.state == FRIGHTENED:
                ghost.get_eaten()
                self.session.add_score(self.config.points_per_ghost)
            elif ghost.state == CHASE and not self.cheats.invincible:
                self._lose_life()
                return True
        return False
