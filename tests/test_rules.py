"""Tests for game/rules.py and game/level.py"""

from game.grid import ALL_WALLS, E, N, S, W
from game.level import build_level, find_start
from game.rules import eat_at, level_won, seed_for_level, touching


def test_seed() -> None:
    """Level 1 uses the config seed, the others are random (0)"""
    assert seed_for_level(1, 42) == 42
    assert seed_for_level(2, 42) == 0


def test_eat() -> None:
    """Eating removes the item and gives the right points"""
    pacgums = {(1, 1)}
    carrots = {(0, 0)}
    assert eat_at((1, 1), pacgums, carrots, 10, 50) == (10, False)
    assert eat_at((0, 0), pacgums, carrots, 10, 50) == (50, True)
    assert eat_at((2, 2), pacgums, carrots, 10, 50) == (0, False)
    assert level_won(pacgums)


def test_touching() -> None:
    """Same cell or swapping cells is a hit"""
    assert touching((0, 0), (1, 0), (2, 0), (1, 0))
    assert touching((0, 0), (1, 0), (1, 0), (0, 0))
    assert not touching((0, 0), (1, 0), (3, 0), (2, 0))


def test_start_avoids_42() -> None:
    """The center is a 42 cell, the start is next to it"""
    maze = [[N | W, N, N | E],
            [W, ALL_WALLS, E],
            [S | W, S, S | E]]
    assert find_start(maze) != (1, 1)


def test_closed_cell_has_no_pacgum() -> None:
    """A cell the player can't reach gets no pacgum"""
    maze = [[N | W, N | E | S, ALL_WALLS],
            [W | S, N | S, N | S | E]]
    level = build_level(maze)
    for cell in level.pacgums:
        assert cell != (2, 0)
    assert (2, 0) not in level.super_pacgums
