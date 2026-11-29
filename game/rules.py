"""Small game rules: eating, touching a ghost, seeds, winning"""

from game.grid import Position

RANDOM_SEED = 0


def seed_for_level(level_number: int, first_seed: int) -> int:
    """Return the seed of a level

    Level 1 always uses the config seed, so the first maze is always
    the same. Other levels use 0, which means random in the package.

    Args:
        level_number: level number, starting at 1,
        first_seed: seed from the config

    Returns:
        the seed to give to the maze loader
    """
    if level_number == 1:
        return first_seed
    return RANDOM_SEED


def eat_at(pos: Position, pacgums: set[Position],
           super_pacgums: set[Position], pacgum_points: int,
           super_points: int) -> tuple[int, bool]:
    """Eat what is on the cell and remove it from the maze

    Args:
        pos: cell of the player,
        pacgums: cells with a small pacgum, changed in place,
        super_pacgums: cells with a carrot, changed in place,
        pacgum_points: points for a small pacgum,
        super_points: points for a carrot

    Returns:
        the points won and True if a carrot was eaten
    """
    if pos in pacgums:
        pacgums.remove(pos)
        return pacgum_points, False
    if pos in super_pacgums:
        super_pacgums.remove(pos)
        return super_points, True
    return 0, False


def touching(player_old: Position, player_new: Position,
             ghost_old: Position, ghost_new: Position) -> bool:
    """Check if the player and a ghost meet in this frame

    Same cell is a hit. Swapping cells in the same frame is a hit too,
    otherwise they could walk through each other.

    Args:
        player_old: player cell before the frame,
        player_new: player cell after the frame,
        ghost_old: ghost cell before the frame,
        ghost_new: ghost cell after the frame

    Returns:
        True if they touch
    """
    if player_new == ghost_new:
        return True
    return player_new == ghost_old and ghost_new == player_old


def level_won(pacgums: set[Position]) -> bool:
    """Check if the level is won, all small pacgums are eaten

    Args:
        pacgums: cells with a small pacgum left

    Returns:
        True when no pacgum is left
    """
    return len(pacgums) == 0
