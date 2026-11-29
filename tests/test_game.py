"""Tests for game/game.py: cheats, ghosts and levels"""

from data.config import Config
from game.actions import Action
from game.cheat import FREEZE, INVINCIBLE, NO_CHEAT, SPEED
from game.game import LOST, PLAYING, WON, Game
from game.ghost import EATEN, FRIGHTENED


def test_new_game() -> None:
    """Level 1 starts with everything in place"""
    game = Game(Config())
    assert game.state == PLAYING
    assert len(game.ghosts) == 4
    assert len(game.super_pacgums) == 4
    assert game.player.pos not in game.pacgums


def test_same_first_maze() -> None:
    """The first maze is always the same (fixed seed)"""
    assert Game(Config()).maze == Game(Config()).maze


def test_skip_to_victory() -> None:
    """Skipping all levels wins the game"""
    game = Game(Config())
    for _ in range(10):
        game.handle_action(Action.CHEAT_SKIP_LEVEL)
    assert game.state == WON


def test_extra_life() -> None:
    """Cheat 4 adds a life"""
    game = Game(Config())
    game.handle_action(Action.CHEAT_LIFE_EXTRA)
    assert game.session.lives == 4


def test_caught_loses_life() -> None:
    """A chasing ghost on the player costs a life and resets positions"""
    game = Game(Config())
    game.ghosts[0].pos = game.player.pos
    game.update(0.01)
    assert game.session.lives == 2
    assert game.ghosts[0].pos == game.ghosts[0].spawn


def test_invincible() -> None:
    """With cheat 1, a ghost can't catch the player"""
    game = Game(Config())
    game.handle_action(Action.CHEAT_INVINCIBLE)
    game.ghosts[0].pos = game.player.pos
    game.update(0.01)
    assert game.session.lives == 3


def test_eat_frightened_ghost() -> None:
    """A frightened ghost is eaten and gives points"""
    game = Game(Config())
    ghost = game.ghosts[0]
    ghost.frighten()
    assert ghost.state == FRIGHTENED
    ghost.pos = game.player.pos
    game.update(0.01)
    assert ghost.state == EATEN
    assert game.session.score == 200


def test_game_over() -> None:
    """No lives left - the game is lost"""
    game = Game(Config(lives=1))
    game.ghosts[0].pos = game.player.pos
    game.update(0.01)
    assert game.state == LOST


def test_time_up() -> None:
    """Time up costs a life and restarts the timer"""
    game = Game(Config())
    game.update(91)
    assert game.session.lives == 2
    assert game.session.time_left == 90


def test_one_cheat_mode_at_a_time() -> None:
    """A new cheat mode turns the old one off, same key turns it off"""
    game = Game(Config())
    game.handle_action(Action.CHEAT_INVINCIBLE)
    assert game.cheats.mode == INVINCIBLE
    game.handle_action(Action.CHEAT_SPEED)
    assert game.cheats.mode == SPEED
    assert not game.cheats.is_invincible()
    game.handle_action(Action.CHEAT_SPEED)
    assert game.cheats.mode == NO_CHEAT


def test_extra_life_keeps_mode() -> None:
    """Extra life is not a mode, the mode that is on stays on"""
    game = Game(Config())
    game.handle_action(Action.CHEAT_FREEZE)
    game.handle_action(Action.CHEAT_LIFE_EXTRA)
    assert game.cheats.mode == FREEZE
