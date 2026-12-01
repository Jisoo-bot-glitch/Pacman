"""Tests for game/player.py, run with: python3 -m pytest tests"""

from game.grid import E, N, S, W
from game.mover import NO_DIRECTION, Mover
from game.player import Player


def open_maze() -> list[list[int]]:
    """A 3x3 maze with only the outer walls

    Returns:
        the grid, read as maze[y][x]
    """
    return [[N | W, N, N | E],
            [W, 0, E],
            [S | W, S, S | E]]


def test_no_move_before_step() -> None:
    """The player waits 1 / speed seconds before the first step"""
    player = Player((1, 1), speed=2.0)
    player.set_direction(E)
    player.update(open_maze(), 0.3)
    assert player.pos == (1, 1)
    player.update(open_maze(), 0.3)
    assert player.pos == (2, 1)


def test_stops_at_wall() -> None:
    """The player can't go through the outer wall"""
    player = Player((1, 1), speed=10.0)
    player.set_direction(E)
    for _ in range(10):
        player.update(open_maze(), 0.1)
    assert player.pos == (2, 1)


def test_turn_is_remembered() -> None:
    """A turn asked early is used as soon as there is no wall"""
    maze = [[N | W, N | S, N | E],
            [W | E, N | W | E, W | E],
            [S | W, S, S | E]]
    player = Player((0, 0), speed=10.0)
    player.set_direction(E)
    player.update(maze, 0.1)
    assert player.pos == (1, 0)
    player.set_direction(S)
    player.update(maze, 0.1)
    assert player.pos == (2, 0)
    player.update(maze, 0.1)
    assert player.pos == (2, 1)
    assert player.direction == S


def test_respawn() -> None:
    """Respawn goes back to start and stops"""
    player = Player((1, 1), speed=10.0)
    player.set_direction(W)
    player.update(open_maze(), 0.1)
    player.respawn()
    assert player.pos == (1, 1)
    assert player.direction == NO_DIRECTION


def test_player_is_a_mover() -> None:
    """The wall rule comes from Mover, shared with the ghosts"""
    player = Player((1, 1))
    assert isinstance(player, Mover)
    assert player.can_go(open_maze(), E)
    assert not player.can_go(open_maze(), NO_DIRECTION)


def test_mover_wall_rule() -> None:
    """can_go is False on an outer wall, step moves one cell"""
    mover = Mover((0, 0), 5.0)
    assert not mover.can_go(open_maze(), N)
    assert not mover.can_go(open_maze(), W)
    mover.direction = E
    mover.step()
    assert mover.pos == (1, 0)
