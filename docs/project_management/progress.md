# Progress

## Week 1 (Nov 11–17)

### Jisoo
- Tested pygame on Python 3.14: it fails to install, so we use pygame-ce
  (same `import pygame`). Checked on Mac and school Linux.
- Studied the assigned mazegenerator package: real call, (x, y) order,
  wall bits (N=1, E=2, S=4, W=8), "42" cells = 15, global random seed.
- Wrote the day-1 decisions and the file ownership tree with Elvira.
- `game/grid.py`: directions, `can_move`, `ALL_WALLS`.
- `game/ghost.py`: skeleton (states and `Ghost` class).
- Packaging practice: PyInstaller build on school Linux, fixed missing
  assets with `BASE_DIR` and `--add-data`, uploaded a draft to itch.io,
  downloaded it and ran it.
- `ui/game_view.py`: `window_size`, `cell_to_pixel`, `draw_maze`,
  `draw_pacgums`, `draw_ghosts`, `draw_player`, fish decoration on the "42".
- `ui/sprites.py`: loads every sprite once into a dict.
- Sprites: rabbit, 4 cats, frightened cats (blue and white), leaf, carrot, 2 fish.
- `try_view.py`: temporary demo with fake data.
- Reviewed Elvira's first PR.
- `game/ghost_ai.py`: `neighbors` and `next_step` (BFS chase). First solved
  a 3×3 maze by hand on paper, then wrote the code and checked it gives the
  same answer. Passes `mypy --strict`.
- `try_view.py`: press Space and the 4 ghosts move one cell toward the rabbit.
  They go around the "42" and never enter dead ends.
- Planned vs actual: BFS was planned for week 2, started and done on Nov 16.
- `game/ghost.py`: `speed` and `update(maze, target, dt)`. Ghosts move by
  themselves, one cell every 1 / speed seconds, using `dt` from the clock,
  so the speed does not depend on the frame rate.
- Planned vs actual: ghost speed was planned for Nov 18, done on Nov 16.

![Week 1 timeline](images/asana_timeline_week1.png)

### Elvira
- Read the subject with Jisoo and agreed on the split: one owner per file.
- Decisions with Jisoo: pygame-ce, tile size, `HUD_HEIGHT`, contracts(`player.py`, `session.py`, `actions.py`).
- Project setup: `.venv`, `requirements.txt` (pygame-ce + the assigned wheel in `vendor/`), `.gitignore`, `setup.cfg` (flake8 and mypy skip `.venv`), `Makefile` (install, run, debug, clean, lint, lint-strict).
- Skeletons of the contracts: `Action` enum, `Session` dataclass, `Player`.
- Reviewed Jisoo's PR #1 (ghost, grid, game_view, sprites) in two rounds: 8 points (missing image crash, `ghost.direction`, speed 0, one `draw()` call, docstrings, `DIRECTIONS` in `grid.py`). All fixed by Jisoo.

## Week 2 (Nov 18–24)

### Jisoo
- Reviewed and approved Elvira's PR #2. Both PRs merged into `main`,
  and `main` is now protected (a PR and 1 approval are needed).
- `game/ghost.py`: ghost states CHASE, FRIGHTENED and EATEN, each with a timer.
  `frighten()`, `get_eaten()`, respawn at the spawn corner, `is_blinking`.
- `game/ghost_ai.py`: `run_away_step`. A frightened ghost avoids the BFS step
  toward the rabbit and picks another open cell at random.
- `ui/game_view.py`: frightened cats are drawn blue and blink white in the
  last 2 seconds. Eaten cats are not drawn.
- `try_view.py`: arrow keys move the rabbit, F frightens the cats, E eats them,
  and a simple collision costs a life.
- Tests: 20 tests for `grid.py`, `ghost_ai.py` and `ghost.py`. All pass,
  with `flake8` and `mypy --strict`.
- Found a crash with a test: a frightened speed of 0 divided by zero.
  Wrote the failing test first, then fixed the speed check.
- `INSTRUCTIONS.txt` for the itch.io package, with Elvira's keys and high scores.
- Docs: decisions and risks updated.
- Planned vs actual: flee, states, timers and tests are done.
  Rabbit sprites for the other directions are not done yet (nice to have).
- The Asana trial ended, so we are moving to a GitHub Projects board.

![Week 2 board](images/github_board_week2.png)


### Elvira
- `data/config.py`: JSON with `#` comments, a table of rules (type, default, min, max), clamp + log for wrong values, never crashes, at least 10 levels. Changed the units and limits after Jisoo's review (cells per second, `frightened_time`, respawn 5 s). `tests/test_config.py`: 20 tests.
- PR #2 approved by Jisoo and merged on Nov 20.
- Read the code of the assigned package to know the real interface
  (`size=`, `.maze` property, `seed <= 0` is random, global `random.seed()`).
- Planned the algorithm of `maze_loader.py`.
- Planned vs actual: `game.py` and `app.py`. I was late, so I told Jisoo and moved them to the next week.

## Week 3 (Nov 25 – Dec 1)
 
### Jisoo
- Opened PR #3 with the week 2 work. Elvira reviewed and merged it on Nov 29.
- Created the GitHub Projects board and invited Elvira.
- `test_plan.md`: 30 acceptance tests taken from the subject.
- README draft: every section required by the subject. My parts are written,
- `pac-man.spec`: one executable, `assets/` inside, `config.json` next to it.
  Practice build on school Linux: it runs without the venv, from another folder,
  and finds all images. Found that the first build used another project's venv,
  so I rebuilt it with the project venv.
- `ui/hud.py` (Elvira asked me to take it): score, lives, level and time on the
  left, title on the right. The maze moved down below the HUD (one line in
  `cell_to_pixel`). Outside the maze is navy blue.
- The HUD shows the cheat mode under the title, and the title uses the small
  font when the window is narrow (15 columns).
- Smaller leaf sprite, after Elvira's play-test.
- Main menu: two rabbit pictures next to the options, checked with the smallest
  window (580 × 484).
- Reviewed Elvira's PRs #19 and #21: flake8, mypy --strict and 67 tests pass,
  and I played from the menu to the highscores.
- While testing I got confused by several cheats on at the same time, so I proposed
  one cheat mode at a time. Elvira did it in `cheat.py`.
- Removed `try_view.py` (the real app works now) and an unused sprite.
- Planned vs actual: connecting everything was planned for Nov 27 and done on
  Nov 29. Packaging on Nov 30, as planned.
![Week 3 board](images/github_board_week3.png)
 
### Elvira
- `game/maze_loader.py`: checks the package result, closes the outer walls, makes walls match on both sides, one retry, then `MazeError`.
- `game/level.py`: start cell next to the center, BFS to place leaves only on reachable cells, carrots and cats in the corners.
- `game/player.py`, `game/rules.py`, `game/cheat.py`, `game/game.py`: movement with `dt`, eating, collisions (also when cells are swapped), levels, time limit, cheats.
- `ui/app.py`, `ui/input.py` and the screens (menu, instructions, highscores, pause, game over / victory with the name input). `data/highscore.py`: top 10.
- Tests for highscores, player, rules and game. Played the whole game from the menu to the highscores. PR #19 merged.
- After my play-test, asked Jisoo for smaller leaves and a HUD title that does not cover Level and Time.
- PR #21: one cheat mode at a time (Jisoo's idea), the mode name in the HUD, the tests I forgot in PR #19.
- Makefile: `test` and `package` (PyInstaller) rules.
- `Mover` base class with the wall rule, `Player` inherits it (OOP
  question of the evaluation). README sections (config, highscores, maze loader, game loop, AI usage). `highscores.json` removed from git.
- Planned vs actual: the submission moved from Dec 1 to Dec 2, because my
  part was late.
