# Risks and blocking points

Problems we met (or expected), what they could break, and what we did.

| # | Risk / problem | Impact | What we did | Status |
|---|---|---|---|---|
| 1 | pygame does not install on Python 3.14 (no prebuilt package, needs SDL to compile) | Nobody can run the game | Switched to pygame-ce, same `import pygame`. Tested on Mac and school Linux | ✅ Solved |
| 2 | The assigned mazegenerator package's README is wrong (real call is `MazeGenerator(size=(w, h), ...)`), and it does not check its input | Crashes or wrong mazes | Read its code, wrapped it in `maze_loader.py` with checks and a default size | ✅ Solved (game/maze_loader.py checks the input and the output) |
| 3 | The package calls `random.seed()` on Python's shared random | Our random choices would always be the same | Our code uses its own `random.Random()` | ✅ Solved |
| 4 | Subject forbids functions without an MLX equivalent | A feature could be refused at evaluation | No scale, no rotate, one sprite per direction | ✅ Rule followed |
| 5 | Wall lines were cut at the window edge | Ugly display | Added a 20 px margin. This changed the window size, so we shared the new numbers right away | ✅ Solved |
| 6 | Tile size changed (32 → 36) | Sprites must match the tile exactly | Changed it before drawing any sprite | ✅ Solved |
| 7 | Copyrighted Pac-Man sprites and fonts | Problems when publishing on itch.io | Our own sprites, and a font with a licence that allows publishing (SIL OFL) | ✅ Solved |
| 8 | PyInstaller only builds for the OS it runs on | A Mac build would not run on Linux | Final build will be made on school Linux | ✅ Solved|
| 9 | Packaged game could not find `assets/` (FileNotFoundError) | Game crashes after packaging | `BASE_DIR` from `sys._MEIPASS` / `__file__` and `--add-data "assets:assets"`. Full test: build, zip, upload to itch.io as a draft, download, run | ✅ Solved in practice |
| 10 | Players do not know the name of the executable | They cannot start the game | Final build named `pac-man`, `INSTRUCTIONS.txt` inside the package, run guide on the itch.io page | ✅ Solved (itch.io page and package, Nov 30) |
| 11 | Merge conflicts between our branches | Lost work, wasted time | One owner per file, shared names agreed on day 1 | ✅ No conflict so far |
| 12 | No `.gitignore` yet on Jisoo's branch, so `__pycache__` files went into PR #1 | Useless files in the repo | Removed them, add files by exact name, local ignore list (`.git/info/exclude`) until the shared `.gitignore` is merged | ✅ Solved |
| 13 | Working on two computers (home Mac and school Linux) | Old code, or a push refused by GitHub | `git pull` first every time we change computer. `.venv` made on each computer and never committed | ✅ Rule followed |
| 14 | mypy fails on mazegenerator (no type information) | `make lint-strict` fails | Add `[mypy-mazegenerator.*] ignore_missing_imports = True` to `setup.cfg` | ✅ Solved (Elvira added it) |
| 15 | Reviews take time (PR #1 not reviewed after several days) | Elvira's HUD needs `HUD_HEIGHT` from PR #1 | Kept working on the same branch, reminded Elvira, review planned for Nov 17 | ✅ Solved (both PRs reviewed and merged) |
| 16 | Frightened speed 0 made `1 / speed` divide by zero. The config already keeps it at 0.5 or more, but the Ghost class itself could crash | The game crashes | Found with a test, fixed the speed check, kept the test | ✅ Solved |
| 17 | Crossing collision: the rabbit and a ghost swap cells in the same frame, so they are never on the same cell | The rabbit passes through a ghost | Told Elvira. `touching()` in `rules.py` also checks when they swap cells | ✅ Solved |
| 18 | A frightened ghost can go back and forth in a corner | Looks stuck, the game is a bit easier | Accepted for now. Possible fix: do not go back to the previous cell | ⚠️ Accepted |
| 19 | Double-clicking the executable gives no config file | The game does not start | `INSTRUCTIONS.txt` shows the terminal command | ✅ Documented |
| 20 | `game.py` and `app.py` were not on GitHub until Nov 29 | Many problems at once, close to the deadline | Jisoo finished every part that did not need them. Everything was connected on Nov 29 in 3 reviewed PRs, and Nov 30 stayed free for packaging | ✅ Solved |
| 21 | On a Mac, the bottom of the window is hidden by the Dock (the window is 808 px high) | The red CHEAT text was not visible | The cheat name moved to the HUD on top | ✅ Solved |
| 22 | One wrong comma in `config.json` makes the whole file invalid | The game starts with all the default values | No crash: the game prints the JSON error with its line number. `INSTRUCTIONS.txt` explains it | ⚠️ By design |
| 23 | With a Korean keyboard input on a Mac, letter keys do not reach the game | P (pause) and WASD do nothing | Esc and the arrow keys still work. Use an English keyboard input | ⚠️ Known |
| 24 | `highscores.json` was in git | Our test scores would be shown in the evaluation | Remove it from git and add it to `.gitignore` | ✅ Solved |
| 25 | The first practice build used another project's venv | The package could get other library versions | Always build with the project venv: `make install`, then `make package` | ✅ Solved |


## Blocking points so far

- **Nov 11:** pygame install failure (risk 1).
- **Nov 12:** packaged game could not find its images (risk 9).