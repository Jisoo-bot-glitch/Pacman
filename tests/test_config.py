"""Tests for data/config.py, run with: python3 -m pytest tests"""

from pathlib import Path

from data.config import Config, load_config, _strip_comments


def write_config(folder: Path, text: str) -> str:
    """Write a config file in a temp folder

    Args:
        folder: temp folder given by pytest,
        text: content of the file

    Returns:
        path to the new file
    """
    path = folder / 'config.json'
    path.write_text(text, encoding='utf-8')
    return str(path)


def test_good_file(tmp_path: Path) -> None:
    """Good values are kept, missing ones get the default"""
    config = load_config(write_config(tmp_path, '{"lives": 5, "seed": 7}'))
    assert config.lives == 5
    assert config.seed == 7
    assert config.points_per_pacgum == 10


def test_comments(tmp_path: Path) -> None:
    """Lines starting with # are ignored"""
    text = '# my config\n{\n    # lives\n    "lives": 4\n}\n'
    config = load_config(write_config(tmp_path, text))
    assert config.lives == 4


def test_comments_keep_line_numbers() -> None:
    """Comment lines are emptied, not removed"""
    text = '# a\n{\n# b\n}'
    clean = _strip_comments(text)
    assert clean.count('\n') == text.count('\n')


def test_missing_file(tmp_path: Path) -> None:
    """No file - all defaults"""
    config = load_config(str(tmp_path / 'nope.json'))
    assert config == Config()


def test_not_json_extension(tmp_path: Path) -> None:
    """Not a .json file - all defaults"""
    path = tmp_path / 'config.txt'
    path.write_text('{"lives": 5}', encoding='utf-8')
    config = load_config(str(path))
    assert config == Config()


def test_broken_json(tmp_path: Path) -> None:
    """Broken JSON - all defaults"""
    config = load_config(write_config(tmp_path, '{"lives": 5,,}'))
    assert config == Config()


def test_root_is_not_object(tmp_path: Path) -> None:
    """A list instead of {...} - all defaults"""
    config = load_config(write_config(tmp_path, '[1, 2, 3]'))
    assert config == Config()


def test_binary_file(tmp_path: Path) -> None:
    """Not a text file - all defaults"""
    path = tmp_path / 'config.json'
    path.write_bytes(b'\xff\xfe\x00\x01')
    config = load_config(str(path))
    assert config == Config()


def test_unknown_key(tmp_path: Path) -> None:
    """Unknown keys are ignored"""
    config = load_config(write_config(tmp_path, '{"banana": 1}'))
    assert config == Config()


def test_lives(tmp_path: Path) -> None:
    """Limits, wrong types, NaN and floats for an int key"""
    cases = [
        ('1', 1),
        ('9', 9),
        ('0', 1),
        ('50', 9),
        ('-3', 1),
        ('true', 3),
        ('"abc"', 3),
        ('null', 3),
        ('NaN', 3),
        ('Infinity', 3),
        ('3.0', 3),
        ('3.7', 3),
    ]
    for raw, expected in cases:
        config = load_config(write_config(tmp_path, '{"lives": ' + raw + '}'))
        assert config.lives == expected, raw
        assert isinstance(config.lives, int)


def test_seed(tmp_path: Path) -> None:
    """Seed 0 means random in the package, so it becomes 1. No max"""
    config = load_config(write_config(tmp_path, '{"seed": 0}'))
    assert config.seed == 1
    config = load_config(write_config(tmp_path, '{"seed": 999999999}'))
    assert config.seed == 999999999


def test_points_never_zero(tmp_path: Path) -> None:
    """The score must go up, so points are at least 1"""
    keys = ['points_per_pacgum', 'points_per_super_pacgum',
            'points_per_ghost']
    for key in keys:
        config = load_config(write_config(tmp_path, '{"' + key + '": 0}'))
        assert getattr(config, key) == 1, key


def test_speed_never_zero(tmp_path: Path) -> None:
    """Speed 0 would divide by zero in the ghost code"""
    config = load_config(write_config(tmp_path, '{"ghost_speed": 0}'))
    assert config.ghost_speed > 0


def test_highscore_filename(tmp_path: Path) -> None:
    """Spaces are removed, empty or not text - default"""
    text = '{"highscore_filename": "  top.json "}'
    assert load_config(write_config(tmp_path, text)).highscore_filename \
        == 'top.json'
    text = '{"highscore_filename": ""}'
    assert load_config(write_config(tmp_path, text)).highscore_filename \
        == 'highscores.json'
    text = '{"highscore_filename": 5}'
    assert load_config(write_config(tmp_path, text)).highscore_filename \
        == 'highscores.json'


def test_no_levels(tmp_path: Path) -> None:
    """No levels key - 10 default levels"""
    config = load_config(write_config(tmp_path, '{}'))
    assert len(config.levels) == 10


def test_few_levels(tmp_path: Path) -> None:
    """Less than 10 levels - filled with default ones at the end"""
    text = '{"levels": [{"width": 25, "height": 15}]}'
    config = load_config(write_config(tmp_path, text))
    assert len(config.levels) == 10
    assert config.levels[0].width == 25
    assert config.levels[0].height == 15
    assert config.levels[1].width == 20


def test_level_size(tmp_path: Path) -> None:
    """Too big or too small maze size is clamped"""
    text = '{"levels": [{"width": 100, "height": 2}]}'
    config = load_config(write_config(tmp_path, text))
    assert config.levels[0].width == 30
    assert config.levels[0].height == 11


def test_bad_level(tmp_path: Path) -> None:
    """A wrong level is replaced, not removed"""
    text = '{"levels": ["oops", {"width": 16, "height": 12}]}'
    config = load_config(write_config(tmp_path, text))
    assert config.levels[0].width == 20
    assert config.levels[1].width == 16


def test_levels_not_a_list(tmp_path: Path) -> None:
    """levels is not a list - 10 default levels"""
    config = load_config(write_config(tmp_path, '{"levels": 5}'))
    assert len(config.levels) == 10


def test_many_levels(tmp_path: Path) -> None:
    """More than 10 levels are all kept"""
    one = '{"width": 15, "height": 11}'
    levels = []
    for _ in range(12):
        levels.append(one)
    text = '{"levels": [' + ', '.join(levels) + ']}'
    config = load_config(write_config(tmp_path, text))
    assert len(config.levels) == 12
