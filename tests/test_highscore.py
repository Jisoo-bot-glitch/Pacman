"""Tests for data/highscore.py, run with: python3 -m pytest tests"""

from pathlib import Path

from data.highscore import (Score, add_score, is_valid_name,
                            load_highscores, save_highscores)


def test_valid_names() -> None:
    """Letters, digits and spaces, 1 to 10 characters"""
    assert is_valid_name('Elvira')
    assert is_valid_name('Jisoo 42')
    assert is_valid_name('abcdefghij')
    assert not is_valid_name('')
    assert not is_valid_name('   ')
    assert not is_valid_name('abcdefghijk')
    assert not is_valid_name('bob!')
    assert not is_valid_name('élodie')


def test_missing_file(tmp_path: Path) -> None:
    """No file yet - empty list"""
    assert load_highscores(str(tmp_path / 'nope.json')) == []


def test_broken_file(tmp_path: Path) -> None:
    """Broken JSON or not a list - empty list"""
    path = tmp_path / 'scores.json'
    path.write_text('{oops', encoding='utf-8')
    assert load_highscores(str(path)) == []
    path.write_text('{"name": "a"}', encoding='utf-8')
    assert load_highscores(str(path)) == []


def test_wrong_lines_are_skipped(tmp_path: Path) -> None:
    """Bad names, bad scores and negative scores are skipped"""
    path = tmp_path / 'scores.json'
    text = ('[{"name": "ok", "score": 5}, {"name": "bad!", "score": 1},'
            ' {"name": "neg", "score": -3}, {"name": "b", "score": true},'
            ' "line", {"name": "two", "score": 9}]')
    path.write_text(text, encoding='utf-8')
    assert load_highscores(str(path)) == [Score('two', 9), Score('ok', 5)]


def test_save_and_load(tmp_path: Path) -> None:
    """What is saved comes back the same"""
    path = str(tmp_path / 'scores.json')
    scores = [Score('a', 30), Score('b', 10)]
    assert save_highscores(path, scores)
    assert load_highscores(path) == scores


def test_save_in_missing_folder(tmp_path: Path) -> None:
    """A folder that does not exist - False, no crash"""
    path = str(tmp_path / 'no' / 'scores.json')
    assert not save_highscores(path, [Score('a', 1)])


def test_top_ten(tmp_path: Path) -> None:
    """Only the 10 best stay, best first"""
    scores: list[Score] = []
    for i in range(12):
        scores = add_score(scores, 'p' + str(i), i * 10)
    assert len(scores) == 10
    assert scores[0] == Score('p11', 110)
    assert scores[-1] == Score('p2', 20)
