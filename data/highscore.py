"""Top 10 highscores saved in a JSON file, robust to file errors"""

import json
import logging
from typing import NamedTuple

logger = logging.getLogger(__name__)

MAX_SCORES = 10
MAX_NAME = 10


class Score(NamedTuple):
    """One line of the highscores

    Attributes:
        name: player name, 1 to 10 letters, digits or spaces,
        score: points, never negative
    """

    name: str
    score: int


def is_valid_name(name: str) -> bool:
    """Check a player name: max 10 characters, letters, digits, spaces

    Only ASCII letters, because the game font can't draw the others.
    A name with only spaces is not valid.

    Args:
        name: the name to check

    Returns:
        True if the name can be saved
    """
    if len(name) == 0 or len(name) > MAX_NAME:
        return False
    if name.strip() == '':
        return False
    for char in name:
        if not char.isascii():
            return False
        if not (char.isalnum() or char == ' '):
            return False
    return True


def _sort_and_cut(scores: list[Score]) -> list[Score]:
    """Sort from best to worst and keep only the top 10

    Args:
        scores: any list of scores

    Returns:
        a new list, at most MAX_SCORES long
    """
    result = sorted(scores, key=lambda line: line.score, reverse=True)
    return result[:MAX_SCORES]


def load_highscores(path: str) -> list[Score]:
    """Read the highscores file. Never raises

    Missing file - empty list (first game). Broken file or wrong lines
    are logged and skipped.

    Args:
        path: path to the JSON file

    Returns:
        the top 10, best first
    """
    try:
        with open(path, 'r', encoding='utf-8') as file:
            data = json.load(file)
    except FileNotFoundError:
        logger.info('%s: no highscores yet', path)
        return []
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        logger.warning('%s: cannot read highscores (%s), starting empty',
                       path, error)
        return []
    if not isinstance(data, list):
        logger.warning('%s: highscores must be a list, starting empty',
                       path)
        return []
    scores = []
    for item in data:
        if not isinstance(item, dict):
            logger.warning('%s: skipped a wrong line %r', path, item)
            continue
        name = item.get('name')
        score = item.get('score')
        if not isinstance(name, str) or not is_valid_name(name):
            logger.warning('%s: skipped a wrong name %r', path, name)
            continue
        if isinstance(score, bool) or not isinstance(score, int):
            logger.warning('%s: skipped a wrong score %r', path, score)
            continue
        if score < 0:
            logger.warning('%s: skipped a negative score %r', path, score)
            continue
        scores.append(Score(name, score))
    return _sort_and_cut(scores)


def save_highscores(path: str, scores: list[Score]) -> bool:
    """Write the highscores file. Never raises

    Args:
        path: path to the JSON file,
        scores: the scores to save

    Returns:
        True if the file was written
    """
    data = []
    for line in _sort_and_cut(scores):
        data.append({'name': line.name, 'score': line.score})
    try:
        with open(path, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4)
    except OSError as error:
        logger.error('%s: cannot save highscores (%s)', path,
                     error.strerror)
        return False
    return True


def add_score(scores: list[Score], name: str, score: int) -> list[Score]:
    """Add a new score and keep the top 10

    Args:
        scores: current highscores,
        name: player name, must be valid,
        score: points, negative becomes 0

    Returns:
        a new list with the score added if it is good enough
    """
    new_scores = list(scores)
    new_scores.append(Score(name.strip(), max(0, score)))
    return _sort_and_cut(new_scores)
