"""Build one level from a maze: start, pacgums, carrots, ghost corners"""

from collections import deque
from dataclasses import dataclass

from game.ghost_ai import neighbors
from game.grid import ALL_WALLS, Position

GHOST_NAMES = ['red', 'pink', 'cyan', 'orange']


@dataclass
class Level:
    """Everything placed in the maze at the start of a level

    Attributes:
        start: player start cell, the open cell nearest the center,
        corners: the 4 corners of the maze, for ghosts and carrots,
        pacgums: cells with a small pacgum,
        super_pacgums: cells with a carrot
    """

    start: Position
    corners: list[Position]
    pacgums: set[Position]
    super_pacgums: set[Position]


def find_start(maze: list[list[int]]) -> Position:
    """Find the open cell nearest the center of the maze

    The center can be a "42" cell (all walls), so we look at every
    cell that is not a "42" cell and keep the closest one.

    Args:
        maze: the grid, read as maze[y][x]

    Returns:
        the start cell as (x, y)
    """
    height = len(maze)
    width = len(maze[0])
    center_x = width // 2
    center_y = height // 2
    best = (0, 0)
    best_distance = -1
    for y in range(height):
        for x in range(width):
            if maze[y][x] == ALL_WALLS:
                continue
            distance = abs(x - center_x) + abs(y - center_y)
            if best_distance == -1 or distance < best_distance:
                best = (x, y)
                best_distance = distance
    return best


def reachable_cells(maze: list[list[int]], start: Position) -> set[Position]:
    """Find all cells the player can walk to from start (BFS)

    The "42" pattern can close some cells, a pacgum there could never
    be eaten and the level could not be won.

    Args:
        maze: the grid, read as maze[y][x],
        start: cell where the walk begins

    Returns:
        every cell reachable from start, start included
    """
    seen: set[Position] = {start}
    queue: deque[Position] = deque([start])
    while queue:
        cell = queue.popleft()
        for next_cell in neighbors(maze, cell):
            if next_cell not in seen:
                seen.add(next_cell)
                queue.append(next_cell)
    return seen


def build_level(maze: list[list[int]]) -> Level:
    """Place the player, the pacgums and the carrots

    Carrots go in the 4 corners, pacgums on every other reachable
    cell except the start.

    Args:
        maze: the grid, read as maze[y][x]

    Returns:
        the new level
    """
    height = len(maze)
    width = len(maze[0])
    start = find_start(maze)
    corners = [(0, 0), (width - 1, 0), (0, height - 1),
               (width - 1, height - 1)]
    reachable = reachable_cells(maze, start)
    super_pacgums = set()
    for corner in corners:
        if corner in reachable:
            super_pacgums.add(corner)
    pacgums = set()
    for cell in reachable:
        if cell != start and cell not in super_pacgums:
            pacgums.add(cell)
    return Level(start, corners, pacgums, super_pacgums)
