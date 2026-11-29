"""Get a maze from the assigned A-Maze-ing package and make it safe"""

import logging

from data.config import LevelConfig
from game.grid import N, E, S, W

logger = logging.getLogger(__name__)

FALLBACK_LEVEL = LevelConfig()


class MazeError(Exception):
    """The package could not give a usable maze, even with the fallback"""


def _generate(width: int, height: int, seed: int) -> object:
    """Call the package and return what it gives, or None

    The package is imported here, so a missing package gives a clear
    message and not a traceback. Any error from the package is caught,
    because we can't know what it raises.

    Args:
        width: number of cells on x,
        height: number of cells on y,
        seed: 0 means a random maze

    Returns:
        the raw maze from the package, or None if it failed
    """
    try:
        from mazegenerator import MazeGenerator
    except ImportError:
        logger.error('mazegenerator is not installed, run make install')
        return None
    try:
        generator = MazeGenerator(size=(width, height), perfect=False,
                                  seed=seed)
        return generator.maze
    except Exception as error:
        logger.warning('maze generator failed for %dx%d (%s)',
                       width, height, error)
        return None


def _copy_maze(raw: object, width: int,
               height: int) -> list[list[int]] | None:
    """Check the shape of the raw maze and return our own copy

    We copy it so we never change the list inside the package.

    Args:
        raw: what the package returned,
        width: expected number of cells on x,
        height: expected number of cells on y

    Returns:
        a new maze[y][x] with cells from 0 to 15, or None if the shape
        is wrong
    """
    if not isinstance(raw, list) or len(raw) != height:
        logger.warning('maze has a wrong number of rows')
        return None
    maze = []
    for row in raw:
        if not isinstance(row, list) or len(row) != width:
            logger.warning('maze has a wrong number of columns')
            return None
        new_row = []
        for cell in row:
            # bool must be checked first, because True is an int
            if isinstance(cell, bool) or not isinstance(cell, int):
                logger.warning('maze has a cell that is not a number')
                return None
            if cell < 0 or cell > 15:
                logger.warning('maze has a cell out of 0-15: %d', cell)
                return None
            new_row.append(cell)
        maze.append(new_row)
    return maze


def _close_border(maze: list[list[int]]) -> int:
    """Add the outer walls if some are missing

    Without them, can_move would let a ghost go out of the grid.

    Args:
        maze: the maze to fix, changed in place

    Returns:
        how many walls were added
    """
    height = len(maze)
    width = len(maze[0])
    fixed = 0
    for x in range(width):
        if not maze[0][x] & N:
            maze[0][x] |= N
            fixed += 1
        if not maze[height - 1][x] & S:
            maze[height - 1][x] |= S
            fixed += 1
    for y in range(height):
        if not maze[y][0] & W:
            maze[y][0] |= W
            fixed += 1
        if not maze[y][width - 1] & E:
            maze[y][width - 1] |= E
            fixed += 1
    return fixed


def _match_neighbors(maze: list[list[int]]) -> int:
    """Make the walls the same on both sides of each cell

    If one side has a wall and the other not, the player could go one
    way but not back. A wall is safer, so we put it on both sides.

    Args:
        maze: the maze to fix, changed in place

    Returns:
        how many walls were added
    """
    height = len(maze)
    width = len(maze[0])
    fixed = 0
    for y in range(height):
        for x in range(width):
            if x + 1 < width:
                right_wall = maze[y][x] & E
                left_wall = maze[y][x + 1] & W
                if right_wall and not left_wall:
                    maze[y][x + 1] |= W
                    fixed += 1
                if left_wall and not right_wall:
                    maze[y][x] |= E
                    fixed += 1
            if y + 1 < height:
                bottom_wall = maze[y][x] & S
                top_wall = maze[y + 1][x] & N
                if bottom_wall and not top_wall:
                    maze[y + 1][x] |= N
                    fixed += 1
                if top_wall and not bottom_wall:
                    maze[y][x] |= S
                    fixed += 1
    return fixed


def _try_level(width: int, height: int,
               seed: int) -> list[list[int]] | None:
    """Generate one maze, check it and fix the walls

    Args:
        width: number of cells on x,
        height: number of cells on y,
        seed: 0 means a random maze

    Returns:
        a safe maze, or None if the package failed
    """
    raw = _generate(width, height, seed)
    if raw is None:
        return None
    maze = _copy_maze(raw, width, height)
    if maze is None:
        return None
    fixed = _close_border(maze) + _match_neighbors(maze)
    if fixed > 0:
        logger.warning('maze had %d broken walls, fixed', fixed)
    return maze


def load_maze(level: LevelConfig, seed: int) -> list[list[int]]:
    """Return a safe maze for one level

    If the package fails, we try once more with the default size.
    We don't retry forever, so the game can never freeze here.

    Args:
        level: maze size from the config,
        seed: the config seed for level 1, 0 for a random maze

    Returns:
        maze[y][x] with closed outer walls and matching walls

    Raises:
        MazeError: if the fallback maze also failed
    """
    maze = _try_level(level.width, level.height, seed)
    if maze is not None:
        return maze
    logger.warning('trying again with %dx%d', FALLBACK_LEVEL.width,
                   FALLBACK_LEVEL.height)
    maze = _try_level(FALLBACK_LEVEL.width, FALLBACK_LEVEL.height, seed)
    if maze is not None:
        return maze
    raise MazeError('could not generate a maze, check the package')
