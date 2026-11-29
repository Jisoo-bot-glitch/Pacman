"""Entry point: python3 pac-man.py config.json (or ./pac-man config.json)"""

import logging
import sys
from pathlib import Path


def main() -> int:
    """Check the argument, read the config and start the game

    Every error ends with a clear message, never a traceback.

    Returns:
        exit code, 0 when everything went well
    """
    logging.basicConfig(level=logging.INFO,
                        format='%(levelname)s: %(message)s')
    program = Path(sys.argv[0]).name
    if len(sys.argv) != 2:
        print(f'Usage: {program} <config.json>', file=sys.stderr)
        return 1
    try:
        from data.config import load_config
        from ui.app import App
        config = load_config(sys.argv[1])
        App(config).run()
    except ImportError as error:
        print(f'Error: {error}, run make install', file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 0
    except Exception as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
